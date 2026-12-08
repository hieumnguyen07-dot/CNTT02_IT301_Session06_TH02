"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def _parse_group_size(raw):
    text = raw.strip()
    if not text:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    try:
        k = int(text)
    except ValueError as exc:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10") from exc

    if not (1 <= k <= 10):
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    return k


def main():
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            free, total = free_count(hall)
            print(f"Còn trống {free}/{total} ghế")

        elif choice == "2":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                booked_seat = book(hall, seat_input)
                print(f"Đã đặt ghế {booked_seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                canceled_seat = cancel(hall, seat_input)
                print(f"Đã hủy ghế {canceled_seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            raw_k = input("Số người: ")
            try:
                k = _parse_group_size(raw_k)
                block = find_block(hall, k)
                if block is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    start_seat, end_seat = block
                    print(f"Gợi ý: {start_seat} đến {end_seat}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
