"""G1 v2 feasibility only. Does not train, fit or split any model."""
import argparse
import hashlib
import tempfile
from pathlib import Path

import duckdb
import pandas as pd
import pyarrow as pa

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
M = RAW / "yt_metadata_en.jsonl.gz"
SIZE = 13636127630
MD5 = "0514b2ee52ffaa2c9c27c539038feb60"


def verify(path):
    if path.stat().st_size != SIZE:
        raise ValueError("Incomplete Zenodo file")
    md5, sha = hashlib.md5(), hashlib.sha256()
    with path.open("rb") as f:
        for buf in iter(lambda: f.read(2**22), b""):
            md5.update(buf)
            sha.update(buf)
    if md5.hexdigest() != MD5:
        raise ValueError("Zenodo MD5 mismatch")
    print("Verified", SIZE, MD5, sha.hexdigest(), flush=True)
    return sha.hexdigest()


def prepare(db, helper, include_views=False):
    db.execute("""CREATE TABLE channels AS SELECT channel, row_number() over ()::INTEGER AS cid
        FROM read_csv(?, delim='\t', header=true, all_varchar=true)""",
               [str(RAW / "df_channels_en.tsv.gz")])
    db.execute("CREATE UNIQUE INDEX idx ON channels(channel)")
    db.execute("""CREATE TABLE weeks AS
        SELECT cid, (datetime::TIMESTAMP + INTERVAL 12 HOUR)::DATE AS wk,
               subs::DOUBLE BETWEEN 10000 AND 100000 AS ok
        FROM read_csv(?, delim='\t', header=true, all_varchar=true) JOIN channels USING(channel)""",
               [str(RAW / "df_timeseries_en.tsv.gz")])
    if db.execute("SELECT count(*) FROM weeks WHERE isodow(wk) <> 1").fetchone()[0]:
        raise ValueError("Expected Monday keys")
    if db.execute("SELECT count(*)-count(DISTINCT (cid,wk)) FROM weeks").fetchone()[0]:
        raise ValueError("Duplicate channel/week")
    db.execute("""CREATE TABLE videos(cid INTEGER NOT NULL, vid VARCHAR, day_id DATE NOT NULL,
                good BOOLEAN, crawl DATE NOT NULL, title_ok BOOLEAN, tags_ok BOOLEAN)""")
    if include_views:
        db.execute("ALTER TABLE videos ADD COLUMN view_count DOUBLE")
    if helper:
        stream = pa.memory_map(str(RAW / "yt_metadata_helper.feather"), "r")
        reader = pa.ipc.open_file(stream)
        db.register("source_rows", pa.RecordBatchReader.from_batches(
            reader.schema, (reader.get_batch(i) for i in range(reader.num_record_batches))))
        source = "source_rows"
        extra = "DATE '2019-10-29', NULL, NULL"
    else:
        source = """read_json(?, format='newline_delimited', columns={
            channel_id:'VARCHAR', display_id:'VARCHAR', upload_date:'TIMESTAMP',
            view_count:'DOUBLE', crawl_date:'TIMESTAMP', title:'VARCHAR', tags:'VARCHAR'})"""
        extra = """crawl_date::DATE, coalesce(length(trim(title))>0,false),
                   coalesce(length(trim(tags, ', '))>0,false)"""
    if include_views:
        extra += ", view_count"
    db.execute(f"""INSERT INTO videos SELECT cid, nullif(trim(display_id),''),
        upload_date::DATE, coalesce(isfinite(view_count) AND view_count>=0,false), {extra}
        FROM {source} LEFT JOIN channels ON channel_id=channel""", [] if helper else [str(M)])
    if helper:
        db.unregister("source_rows")
        stream.close()
    print("Rows loaded", db.execute("SELECT count(*) FROM videos").fetchone(), flush=True)
    db.execute("""CREATE TABLE dup AS SELECT vid FROM videos WHERE vid IS NOT NULL
                  GROUP BY vid HAVING count(*)>1""")
    print("Repeated IDs", db.execute("SELECT count(*) FROM dup").fetchone(), flush=True)


def count_bucket(db, bucket, helper):
    db.execute(f"""CREATE OR REPLACE TEMP TABLE windows AS
      WITH flagged AS (
        SELECT v.*, count(*) OVER (PARTITION BY cid) AS total,
          count(*) OVER (PARTITION BY cid,day_id)>1 OR v.vid IS NULL OR dup.vid IS NOT NULL AS ambiguous
        FROM videos v LEFT JOIN dup USING(vid) WHERE cid%32={bucket}
      )
      SELECT *, count(*) OVER w=21 AND bool_and(good) OVER w
          AND day_id + INTERVAL 6 MONTH <= crawl AS mature,
          NOT bool_or(ambiguous) OVER w AS clean
      FROM flagged WINDOW w AS (PARTITION BY cid ORDER BY day_id,vid ROWS BETWEEN 20 PRECEDING AND CURRENT ROW)""")
    # Week convention: Monday keys, never backfill a missing observation.
    results = []
    for lag in (7, 0):
        steps = ["true", "ok", "ok AND total>=100", "ok AND total>=100 AND mature",
                 "ok AND total>=100 AND mature AND clean"]
        if not helper:
            steps += [steps[4]+" AND title_ok AND tags_ok", steps[4]+" AND title_ok",
                      steps[4]+" AND (title_ok OR tags_ok)"]
        cols = ", ".join(f"count(DISTINCT cid) FILTER ({s}), count(*) FILTER ({s})" for s in steps)
        data = db.execute(f"""SELECT {cols} FROM
            (SELECT *, date_trunc('week', day_id)::DATE-{lag} AS wk FROM windows) LEFT JOIN
            (SELECT * FROM weeks WHERE cid%32={bucket}) t USING(cid, wk)""").fetchone()
        for i, name in enumerate(["0","1","2","3","4","5_both","5_title","5_either"][:len(steps)]):
            results.append([lag, name, *data[2*i:2*i+2]])
    return results


def check_counts(table, helper):
    steps = ["0", "1", "2", "3", "4"]
    text = ["5_both", "5_title", "5_either"]
    expected = steps if helper else steps + text
    if len(table) != 2 * len(expected):
        raise ValueError("Incomplete table")
    for lag in (0, 7):
        rows = table[table.lag_days == lag].set_index("step")
        if set(rows.index) != set(expected) or not rows.index.is_unique:
            raise ValueError("Missing or duplicate filter step")
        if rows.loc["0", "videos"] != 72924794 or rows.loc["0", "channels"] != 136470:
            raise ValueError("Unexpected metadata size, review before publishing")
        if (rows.channels > rows.videos).any() or (rows.channels < 0).any():
            raise ValueError("Invalid counts")
        for column in ("channels", "videos"):
            if not rows.loc[steps, column].is_monotonic_decreasing:
                raise ValueError("Non-cumulative filter")
            if not helper and not rows.loc[text + ["4"], column].is_monotonic_increasing:
                raise ValueError("Invalid title/tag coverage")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--helper", action="store_true", help="Provisional, uses earliest crawl date")
    args = parser.parse_args()
    sha = None if args.helper else verify(M)
    with tempfile.TemporaryDirectory(dir=ROOT / '.venv' if (ROOT / '.venv').is_dir() else None) as tmp:
        db = duckdb.connect(str(Path(tmp)/"v2.db"), config={"memory_limit":"3GB","threads":3,
                            "preserve_insertion_order":False})
        try:
            prepare(db, args.helper)
            rows = []
            for b in range(32):
                rows.extend(count_bucket(db,b,args.helper))
                print("Bucket", b+1, flush=True)
        finally:
            db.close()
    table = pd.DataFrame(rows, columns=["lag_days","step","channels","videos"])
    table = table.groupby(["lag_days","step"],as_index=False).sum()
    if sha:
        table["metadata_sha256"] = sha
    print(table.to_string(index=False))
    file = "v2_filter_helper.csv" if args.helper else "v2_filter_full.csv"
    check_counts(table, args.helper)
    table.to_csv(ROOT/"results"/file, index=False,lineterminator="\n")


if __name__ == "__main__":
    main()
