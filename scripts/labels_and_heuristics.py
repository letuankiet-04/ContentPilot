"""Tạo nhãn "vượt median gần đây của kênh" và dự đoán của các luật heuristic (nhóm C).

Đầu vào: DataFrame video với các cột
    channel_id, video_id, upload_date (datetime), view_count (int)
Đầu ra: thêm các cột
    label            1 nếu view_count > median view_count của k video liền trước cùng kênh, 0 nếu không
    ref_median       median dùng để so (chỉ từ video đăng TRƯỚC video mục tiêu, không rò rỉ)
    h_maj            luật H-maj: đoán 1 nếu >= 50% trong k nhãn gần nhất (đã biết) là 1
    h_last           luật H-last: lặp lại nhãn của video liền trước
Video chưa có đủ k video trước bị bỏ (label = NA).

Người phụ trách: Cao Trần Anh Khoa (LR). Bản nháp 27/12/2026 cho proposal §5.3, §5.8; nhóm chốt k và luật.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def add_labels(df: pd.DataFrame, k: int = 10) -> pd.DataFrame:
    df = df.sort_values(["channel_id", "upload_date", "video_id"]).copy()
    g = df.groupby("channel_id", sort=False)["view_count"]
    # median của k video liền trước, không gồm video hiện tại (shift(1))
    df["ref_median"] = g.transform(lambda s: s.shift(1).rolling(k, min_periods=k).median())
    df["label"] = np.where(df["ref_median"].isna(), np.nan, (df["view_count"] > df["ref_median"]).astype(float))
    return df


def add_heuristics(df: pd.DataFrame, k: int = 10) -> pd.DataFrame:
    """Luật chỉ dùng nhãn của các video TRƯỚC video mục tiêu."""
    df = df.copy()
    g = df.groupby("channel_id", sort=False)["label"]
    prev = g.shift(1)
    frac = g.transform(lambda s: s.shift(1).rolling(k, min_periods=1).mean())
    df["h_maj"] = np.where(frac.isna(), np.nan, (frac >= 0.5).astype(float))
    df["h_last"] = prev
    return df


if __name__ == "__main__":
    # Ví dụ nhỏ để kiểm tra bằng tay (3 trường hợp tính tay trong README của scripts/)
    rows = []
    rng = np.random.default_rng(20261227)
    for ch in ["A", "B"]:
        for i in range(15):
            rows.append((ch, f"{ch}{i:02d}", pd.Timestamp("2018-01-01") + pd.Timedelta(days=7 * i), int(rng.integers(100, 1000))))
    demo = pd.DataFrame(rows, columns=["channel_id", "video_id", "upload_date", "view_count"])
    out = add_heuristics(add_labels(demo, k=5), k=5)
    print(out.head(12).to_string(index=False))
