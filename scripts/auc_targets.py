"""G3 feasibility only. Extract retrospective labels locally, never fit a model."""
from pathlib import Path
import tempfile

import duckdb
import pandas as pd

if __package__:
    from .filter_v2 import ROOT, M, verify, prepare, count_bucket
else:
    from filter_v2 import ROOT, M, verify, prepare, count_bucket


def extract(db, b):
    count_bucket(db, b, False)
    db.execute(f"""INSERT INTO targets
      WITH labeled AS (
        SELECT cid, day_id, title_ok, tags_ok, total, mature, clean,
          view_count > median(view_count) OVER (
            PARTITION BY cid ORDER BY day_id,vid ROWS BETWEEN 20 PRECEDING AND 1 PRECEDING
          ) AS y
        FROM windows
      )
      SELECT channel, day_id, y, tags_ok FROM labeled
      JOIN channels USING(cid)
      JOIN (SELECT * FROM weeks WHERE cid%32={b}) t USING(cid)
      WHERE t.wk=date_trunc('week', day_id)::DATE-7 AND t.ok AND total>=100
        AND mature AND clean AND title_ok""")


def main():
    sha = verify(M)
    with tempfile.TemporaryDirectory(dir=ROOT / ".venv") as tmp:
        db = duckdb.connect(str(Path(tmp)/"labels.db"), config={
            "memory_limit":"3GB", "threads":3, "preserve_insertion_order":False})
        try:
            prepare(db, False, include_views=True)
            db.execute("CREATE TABLE targets(channel VARCHAR, day_id DATE, y BOOLEAN NOT NULL, tags_ok BOOLEAN)")
            for b in range(32):
                extract(db, b)
                print("Bucket", b+1, flush=True)
            ref = pd.read_csv(ROOT/"results/v2_filter_full.csv")
            for step, where in (("5_both", "tags_ok"), ("5_title", "true")):
                row = ref[(ref.lag_days==7) & (ref.step==step)].iloc[0]
                counts = db.execute(f"SELECT count(DISTINCT channel), count(*) FROM targets WHERE {where}").fetchone()
                if sha != row.metadata_sha256 or counts != (row.channels, row.videos):
                    raise ValueError("Mismatch with verified G1 counts")
            db.execute("COPY (SELECT * FROM targets ORDER BY channel, day_id) TO ? (FORMAT PARQUET)",
                       [str(ROOT/".venv/v2_targets.parquet")])
        finally:
            db.close()


if __name__ == "__main__":
    main()
