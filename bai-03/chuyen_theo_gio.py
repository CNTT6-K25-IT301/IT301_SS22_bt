
"""Khung giờ đông chuyến của ứng dụng gọi xe Be: cửa sổ trượt k giờ."""


def make_trips():
    """Có sẵn. Số chuyến xe mỗi giờ trong một ngày."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260, 340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(text, hours):
    """Có sẵn. Kiểm tra số giờ của khung."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= hours:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến %d" % hours)
    return int(t)


def window_sums(trips, k):
    """Tính tổng các khung k giờ liên tiếp bằng cửa sổ trượt."""
    if not isinstance(k, int) or isinstance(k, bool):
        return []

    n = len(trips)

    if k < 1 or k > n:
        return []

    # Tính tổng cửa sổ đầu tiên.
    current_sum = sum(trips[:k])
    result = [current_sum]

    # Mỗi bước thêm giờ mới và bỏ giờ cũ.
    for i in range(k, n):
        current_sum += trips[i] - trips[i - k]
        result.append(current_sum)

    return result


def busiest(trips, k):
    """Tìm khung đông nhất, nếu bằng nhau chọn khung sớm nhất."""
    sums = window_sums(trips, k)

    if not sums:
        return None

    max_sum = sums[0]
    start = 0

    for i in range(1, len(sums)):
        if sums[i] > max_sum:
            max_sum = sums[i]
            start = i

    return start, max_sum


def quietest(trips, k):
    """Tìm khung vắng nhất, nếu bằng nhau chọn khung sớm nhất."""
    sums = window_sums(trips, k)

    if not sums:
        return None

    min_sum = sums[0]
    start = 0

    for i in range(1, len(sums)):
        if sums[i] < min_sum:
            min_sum = sums[i]
            start = i

    return start, min_sum


def moving_average(trips, k):
    """Tính trung bình trượt k giờ, làm tròn một chữ số thập phân."""
    sums = window_sums(trips, k)

    if not sums:
        return []

    return [round(total / k, 1) for total in sums]
