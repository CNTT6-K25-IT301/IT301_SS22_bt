
"""Nhập lô mã đơn giao hàng của Ahamove: phát hiện mã lặp bằng bảng băm, duyệt lô một lượt."""


def make_stock():
    """Các mã đơn đã có trong hệ thống."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa và kiểm tra định dạng."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách lô mã, chuẩn hóa và giữ nguyên thứ tự cùng các mã lặp."""
    items = [item.strip() for item in text.split(",") if item.strip()]

    if not items:
        raise ValueError("Lô không có mã nào")

    codes = []
    for item in items:
        codes.append(normalize(item))

    return codes


def first_duplicate(codes):
    """Tìm lần lặp đầu tiên bằng bảng băm."""
    first_positions = {}

    for index, code in enumerate(codes, start=1):
        if code in first_positions:
            return first_positions[code], index

        first_positions[code] = index

    return None


def import_batch(stock, known, codes):
    """Nhập mã mới, bỏ mã đã tồn tại hoặc bị lặp trong cùng lô."""
    added = 0
    skipped = []

    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1

    return added, skipped


def position_of(positions, text):
    """Tra vị trí mã đơn bằng từ điển, không duyệt danh sách."""
    code = normalize(text)
    return positions.get(code)
