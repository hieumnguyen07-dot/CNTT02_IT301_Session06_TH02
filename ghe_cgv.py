"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

import re

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]
_SEAT_PATTERN = re.compile(r"^([A-Za-z])([0-9]+)$")


def _is_strict_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _format_seat(row_idx, col_idx):
    return f"{chr(ord('A') + row_idx)}{col_idx + 1}"


def make_hall(rows, cols):
    if not (_is_strict_int(rows) and _is_strict_int(cols)):
        raise ValueError("Kích thước phòng không hợp lệ")
    if not (1 <= rows <= 26 and 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    cleaned = text.strip()
    match = _SEAT_PATTERN.fullmatch(cleaned)
    if not match:
        raise ValueError("Ghế không hợp lệ")

    row_char, num_str = match.group(1).upper(), match.group(2)
    seat_num = int(num_str)
    row_idx = ord(row_char) - ord("A")
    col_idx = seat_num - 1

    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0

    if seat_num < 1 or row_idx < 0 or row_idx >= num_rows or col_idx < 0 or col_idx >= num_cols:
        raise ValueError("Ghế ngoài phòng chiếu")

    return (row_idx, col_idx)


def book(hall, text):
    row_idx, col_idx = parse_seat(hall, text)
    seat_name = _format_seat(row_idx, col_idx)

    if hall[row_idx][col_idx] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")

    hall[row_idx][col_idx] = "X"
    return seat_name


def cancel(hall, text):
    row_idx, col_idx = parse_seat(hall, text)
    seat_name = _format_seat(row_idx, col_idx)

    if hall[row_idx][col_idx] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")

    hall[row_idx][col_idx] = "."
    return seat_name


def free_count(hall):
    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0
    total = num_rows * num_cols
    free = sum(1 for row in hall for cell in row if cell == ".")
    return (free, total)


def find_block(hall, k):
    if not _is_strict_int(k) or k <= 0:
        return None

    num_cols = len(hall[0]) if hall else 0
    if k > num_cols:
        return None

    for row_idx, row in enumerate(hall):
        streak = 0
        for col_idx, cell in enumerate(row):
            if cell == ".":
                streak += 1
                if streak == k:
                    start_col = col_idx - k + 1
                    return (_format_seat(row_idx, start_col), _format_seat(row_idx, col_idx))
            else:
                streak = 0

    return None
