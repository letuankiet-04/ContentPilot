"""Tạo nhãn "vượt median gần đây của kênh" và dự đoán của các luật heuristic (nhóm C).

Đầu vào: DataFrame video với các cột bắt buộc
    channel_id, video_id, upload_date (datetime hoặc chuỗi ngày hợp lệ), view_count (số không âm, hữu hạn)
Đầu ra: DataFrame đã sắp theo (channel_id, upload_date, video_id), thêm các cột
    ref_median       median view_count của đúng k video liền trước cùng kênh (shift(1), không rò rỉ)
    label            1.0 nếu view_count > ref_median (bất đẳng thức chặt), 0.0 nếu <=; NaN nếu thiếu k video
                     hợp lệ trước đó hoặc view_count đích không hợp lệ (NaN / < 0 / inf)
    h_maj            luật H-maj (đối chứng chính): 1.0 nếu >= 50% trong k nhãn gần nhất trước đó là 1,
                     0.0 nếu < 50%; mặc định require_full_history=True đòi hỏi đủ k nhãn trước (video thứ
                     >= 2k + 1, tức >= 21 khi k = 10, khớp proposal §5.8 & §6.1)
    h_last           luật H-last: lặp lại nhãn của video liền trước (shift(1))
    h_0              luật H-0: luôn đoán 0.0 ("không vượt median") trên mọi dòng hợp lệ (khớp compute_metric.py)

Lưu ý chống rò rỉ thứ tự trong cùng ngày:
    Dữ liệu YouNiverse yt_metadata_helper.feather có upload_date ở độ phân giải ngày (00:00:00).
    Sắp xếp theo video_id chỉ bảo đảm tính lặp lại, không xác nhận thứ tự đăng thật giữa hai video
    cùng ngày của cùng một kênh. Pipeline thực nghiệm (như scripts/mini_pilot.py) cần dùng
    `flag_same_day_uploads()` để phát hiện và loại các cửa sổ chứa ngày đăng trùng trong cùng kênh.

Người phụ trách: Cao Trần Anh Khoa (LR). Đã duyệt & chuẩn hóa ngày 29/12/2026 cho proposal §5 & §6.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

REQUIRED_LABEL_COLS = ("channel_id", "video_id", "upload_date", "view_count")


def _validate_k(k: int) -> None:
    if not isinstance(k, (int, np.integer)) or isinstance(k, bool) or k < 1:
        raise ValueError(f"k must be a positive integer, got {k!r}")


def _sort_channel_timeline(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if "upload_date" in out.columns and not pd.api.types.is_datetime64_any_dtype(out["upload_date"]):
        out["upload_date"] = pd.to_datetime(out["upload_date"], errors="raise")
    sort_cols = [c for c in ("channel_id", "upload_date", "video_id") if c in out.columns]
    if sort_cols:
        out = out.sort_values(sort_cols, kind="mergesort")
    return out


def flag_same_day_uploads(df: pd.DataFrame) -> pd.Series:
    """Trả về Series boolean đánh dấu các dòng có trùng (channel_id, ngày upload_date)."""
    missing = [c for c in ("channel_id", "upload_date") if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns for same-day check: {missing}")
    dates = pd.to_datetime(df["upload_date"], errors="raise").dt.normalize()
    return pd.DataFrame({"channel_id": df["channel_id"], "_day": dates}).duplicated(
        ["channel_id", "_day"], keep=False
    )


def add_labels(df: pd.DataFrame, k: int = 10) -> pd.DataFrame:
    """Tính `ref_median` và nhãn nhị phân `label` (view_count > median của k video trước cùng kênh)."""
    _validate_k(k)
    missing = [c for c in REQUIRED_LABEL_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    out = _sort_channel_timeline(df)
    views = pd.to_numeric(out["view_count"], errors="coerce")
    valid_mask = views.notna() & np.isfinite(views) & (views >= 0)
    clean_views = views.where(valid_mask)

    # Median của đúng k video hợp lệ liền trước, không gồm video hiện tại (shift(1))
    out["ref_median"] = clean_views.groupby(out["channel_id"], sort=False).transform(
        lambda s: s.shift(1).rolling(k, min_periods=k).median()
    )
    out["label"] = np.where(
        out["ref_median"].isna() | (~valid_mask),
        np.nan,
        (views > out["ref_median"]).astype(float),
    )
    return out


def add_heuristics(df: pd.DataFrame, k: int = 10, *, require_full_history: bool = True) -> pd.DataFrame:
    """Tính các luật đối chứng `h_maj`, `h_last`, `h_0` chỉ từ nhãn của video TRƯỚC video mục tiêu.

    Tham số `require_full_history=True` (mặc định, khớp proposal §5.8 & §6.1) yêu cầu đủ `k` nhãn
    hợp lệ liền trước để tính `h_maj` (tức video thứ >= 2k + 1 khi lịch sử liên tục, ví dụ >= 21 khi k = 10).
    """
    _validate_k(k)
    for col in ("channel_id", "label"):
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    out = _sort_channel_timeline(df)
    g = out.groupby("channel_id", sort=False)["label"]
    min_periods = k if require_full_history else 1

    prev = g.shift(1)
    # Dùng tổng và số lượng (2 * pos >= count) thay vì mean() >= 0.5 để tránh sai số dấu phẩy động
    pos_sum = g.transform(lambda s: s.shift(1).rolling(k, min_periods=min_periods).sum())
    win_cnt = g.transform(lambda s: s.shift(1).rolling(k, min_periods=min_periods).count())

    out["h_maj"] = np.where(pos_sum.isna(), np.nan, (2 * pos_sum >= win_cnt).astype(float))
    out["h_last"] = prev
    out["h_0"] = np.where(out["h_maj"].isna(), np.nan, 0.0)
    return out


if __name__ == "__main__":
    # Kiểm nhanh 3 trường hợp tính tay trong scripts/README.md (k = 5)
    hand = pd.DataFrame(
        {
            "channel_id": ["X"] * 8,
            "video_id": [f"X{i:02d}" for i in range(1, 9)],
            "upload_date": pd.date_range("2018-01-01", periods=8, freq="7D"),
            "view_count": [10, 20, 30, 40, 50, 35, 60, 5],
        }
    )
    print("=== Hand check (k=5) ===")
    print(add_heuristics(add_labels(hand, k=5), k=5, require_full_history=False).to_string(index=False))

    # Ví dụ tổng hợp kiểm tra cửa sổ đầy đủ (k = 5 -> video thứ 11 trở đi có đủ h_maj)
    rows = []
    rng = np.random.default_rng(20261227)
    for ch in ["A", "B"]:
        for i in range(15):
            rows.append(
                (ch, f"{ch}{i:02d}", pd.Timestamp("2018-01-01") + pd.Timedelta(days=7 * i), int(rng.integers(100, 1000)))
            )
    demo = pd.DataFrame(rows, columns=["channel_id", "video_id", "upload_date", "view_count"])
    out = add_heuristics(add_labels(demo, k=5), k=5)
    print("\n=== Full-history check (k=5, channel A) ===")
    print(out[out["channel_id"] == "A"].to_string(index=False))
