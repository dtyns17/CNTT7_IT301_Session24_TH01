"""Bảng test cho hàm tính điểm thưởng của Co.opmart: chạy từng dòng (số tiền, điểm mong đợi) với một bản cài đặt và báo dòng sai."""


def make_cases():
    """Có sẵn. Bảng test ban đầu: list (số tiền hóa đơn, điểm mong đợi)."""
    return [(0, 0), (9999, 0), (10000, 1), (250000, 25), (499999, 49)]


def money(value):
    """Có sẵn. 500000 -> "500.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def points_v1(amount):
    """Có sẵn. Bản đang chạy (đúng): mỗi 10.000đ được 1 điểm; hóa đơn từ 500.000đ được nhân đôi."""
    points = amount // 10000
    if amount >= 500000:
        points *= 2
    return points


def points_v2(amount):
    """Có sẵn. Bản mới do nhóm khác viết lại, đang chờ kiểm thử."""
    if amount <= 0:
        raise ValueError("Số tiền phải lớn hơn 0")
    points = amount // 10000
    if amount > 500000:
        points *= 2
    return points


def _to_int(text, low, high, message):
    """Đổi chuỗi chỉ gồm chữ số thành số nguyên trong đoạn [low, high], sai thì báo ValueError(message)."""
    # Giới hạn độ dài để chuỗi số quá dài vẫn nhận đúng thông báo của đề
    if not (text.isascii() and text.isdigit() and len(text) <= 20):
        raise ValueError(message)
    value = int(text)
    if not low <= value <= high:
        raise ValueError(message)
    return value


def parse_case(text):
    """text dạng "500000 100" (số tiền, điểm mong đợi; số tiền được viết dấu chấm): trả (số tiền, điểm). Số tiền từ 0 đến 100000000, điểm từ 0 đến 20000."""
    parts = text.split()
    if len(parts) != 2:
        raise ValueError("Dòng test gồm số tiền và điểm mong đợi")
    # Bỏ dấu chấm phân cách hàng nghìn: "500.000" và "500000" là một số tiền
    amount = _to_int(parts[0].replace(".", ""), 0, 100_000_000,
                     "Số tiền phải là số nguyên từ 0 đến 100000000")
    expected = _to_int(parts[1], 0, 20_000,
                       "Điểm mong đợi phải là số nguyên từ 0 đến 20000")
    return amount, expected


def add_case(cases, amounts, text):
    """Thêm một dòng test vào cuối cases; amounts là tập số tiền đang có trong bảng (cập nhật luôn). Trả dòng đã thêm."""
    amount, expected = parse_case(text)
    # Tra trong set, không duyệt lại cả bảng
    if amount in amounts:
        raise ValueError("Số tiền đã có trong bảng: " + money(amount))
    cases.append((amount, expected))
    amounts.add(amount)
    return amount, expected


def run_table(func, cases):
    """Chạy func với từng dòng test: trả list (số tiền, mong đợi, thực tế, đạt hay không) theo thứ tự bảng. func báo lỗi thì thực tế là chuỗi "lỗi <tên lỗi>" và dòng đó không đạt; các dòng sau vẫn chạy."""
    results = []
    for amount, expected in cases:
        # try nằm trong vòng lặp để một dòng lỗi không làm dừng các dòng sau
        try:
            actual = func(amount)
            passed = actual == expected
        except Exception as error:
            actual = "lỗi " + type(error).__name__
            passed = False
        results.append((amount, expected, actual, passed))
    return results


def summary(results):
    """Trả (số dòng đạt, tổng số dòng, số tiền của dòng sai đầu tiên hoặc None)."""
    passed_count = 0
    first_failed = None
    for amount, _, _, passed in results:
        if passed:
            passed_count += 1
        elif first_failed is None:  # so với None vì số tiền 0 cũng là giá trị hợp lệ
            first_failed = amount
    return passed_count, len(results), first_failed
