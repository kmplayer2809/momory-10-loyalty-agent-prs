"""Danh mục quà đổi bằng điểm (1 điểm tương đương 10đ)."""
CATALOG = {
    "voucher-20k": {"name": "Voucher 20.000đ", "points": 2000},
    "voucher-50k": {"name": "Voucher 50.000đ", "points": 5000},
    "movie-ticket": {"name": "Vé xem phim 2D", "points": 8000},
}


def get_reward(reward_id: str) -> dict:
    if reward_id not in CATALOG:
        raise KeyError(f"không có quà {reward_id}")
    return CATALOG[reward_id]


# == ghi chú thay đổi ==
# - Log mỗi lần đổi quà
# - Thêm quà vé xem phim
# - Thêm test đổi quà khi thiếu điểm
# - Chuẩn hoá thông báo không đủ điểm
# - Cập nhật giá điểm voucher
# - Chuẩn hoá thông báo không đủ điểm
