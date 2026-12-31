"""Nhập lô mã đơn giao hàng của Ahamove: phát hiện mã lặp bằng bảng băm, duyệt lô một lượt."""


def make_stock():
    """Có sẵn. Các mã đơn đã có trong hệ thống (list theo thứ tự nhập)."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Có sẵn. Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa; mã đúng có dạng AH và 6 chữ số, sai thì báo lỗi."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách và chuẩn hóa toàn bộ lô trước khi nhập."""
    parts = [part.strip() for part in text.split(",") if part.strip()]
    if not parts:
        raise ValueError("Lô không có mã nào")
    return [normalize(part) for part in parts]


def first_duplicate(codes):
    """Trả vị trí lần xuất hiện đầu và lần lặp đầu tiên, đếm từ 1."""
    seen = {}
    for position, code in enumerate(codes, 1):
        if code in seen:
            return seen[code], position
        seen[code] = position
    return None


def import_batch(stock, known, codes):
    """Thêm mã mới và ghi nhận mã bị bỏ theo thứ tự gặp."""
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
    """Tra vị trí mã đã chuẩn hóa bằng từ điển."""
    return positions.get(normalize(text))
