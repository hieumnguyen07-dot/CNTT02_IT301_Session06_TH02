# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem sơ đồ ghế | Không nhập thêm (lựa chọn "1", str) | Sơ đồ ghế nhiều dòng kèm ======MÀN HÌNH===== và Còn trống <a>/<n> ghế | Không có bẫy dữ liệu |
| 2\. Đặt ghế | Tên ghế dạng <Chữ><Số> (VD: "C5", "a5", str) | Đã đặt ghế <GHẾ>. (VD: Đã đặt ghế A5.) | \- Sai định dạng (5B, CC5, rỗng): Lỗi: Ghế không hợp lệ<br>- Ngoài phòng (F1, A11, A0): Lỗi: Ghế ngoài phòng chiếu<br>- Đã đặt: Lỗi: Ghế <GHẾ> đã có người đặt |
| 3\. Hủy ghế | Tên ghế dạng <Chữ><Số> (VD: "C6", "c6", str) | Đã hủy ghế <GHẾ>. (VD: Đã hủy ghế C6.) | \- Sai định dạng: Lỗi: Ghế không hợp lệ<br>- Ngoài phòng: Lỗi: Ghế ngoài phòng chiếu<br>- Đang trống: Lỗi: Ghế <GHẾ> chưa được đặt |
| 4\. Tìm ghế ngồi cùng nhau | Số người k (chuỗi số nguyên từ 1 đến 10, str) | Gợi ý: <ghế đầu> đến <ghế cuối> hoặc Không còn đủ ghế liền nhau. | \- Ngoài 1..10 hoặc không phải số nguyên: Lỗi: Số người phải là số nguyên từ 1 đến 10 |
| 5\. Thoát | Lựa chọn "5" (str) | Chúc quý khách xem phim vui vẻ! và thoát vòng lặp | Lựa chọn menu khác 1..5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo phòng chiếu mẫu 5 hàng x 10 ghế bằng make_sample_hall() (các ghế A3, A4, C5, C6, C7, E1 có giá trị "X", còn lại ".").
2. Vào vòng lặp while True:
   * Gọi show_menu() và đọc choice từ input("Chọn chức năng (1-5): ").strip().
   * Nếu choice == "1": gọi render(hall) và free_count(hall), in sơ đồ và dòng Còn trống <a>/<n> ghế.
   * Nếu choice == "2": đọc tên ghế, gọi book(hall, seat_input) trong khối try/except ValueError; thành công in Đã đặt ghế <GHẾ>., lỗi in Lỗi: <thông báo>.
   * Nếu choice == "3": đọc tên ghế, gọi cancel(hall, seat_input) trong khối try/except ValueError; thành công in Đã hủy ghế <GHẾ>., lỗi in Lỗi: <thông báo>.
   * Nếu choice == "4": đọc số người, kiểm tra số nguyên trong \[1, 10\], gọi find_block(hall, k); in gợi ý hoặc Không còn đủ ghế liền nhau.; lỗi định dạng/miền giá trị in Lỗi: Số người phải là số nguyên từ 1 đến 10.
   * Nếu choice == "5": in lời chào tạm biệt và break.
   * Ngược lại: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

### Cách sai: \[\["."\] \* 3\] \* 2

Danh sách ngoài có 2 phần tử, nhưng cả 2 phần tử đều trỏ tới cùng một list độ dài 3 trong bộ nhớ:

```
hall_sai
 ├── [0] ──┐
 └── [1] ──┴──> [".", ".", "."]   (1 list duy nhất trong heap)
```

Khi gán hall_sai\[0\]\[1\] = "X", hall_sai\[1\]\[1\] cũng thành "X". Kiểm chứng: hall_sai\[0\] is hall_sai\[1\] trả về True.

### Cách đúng: \[\["." for \_ in range(cols)\] for \_ in range(rows)\]

Mỗi hàng là một đối tượng list độc lập trên bộ nhớ:

```
hall_dung
 ├── [0] ──> [".", ".", "."]   (list hàng 0)
 └── [1] ──> [".", ".", "."]   (list hàng 1)
```

Khi gán hall_dung\[0\]\[1\] = "X", chỉ hàng 0 thay đổi, hàng 1 giữ nguyên. Kiểm chứng: hall_dung\[0\] is hall_dung\[1\] trả về False.

## 4. Công thức chỉ số và Big-O

Với ghế có dạng <Chữ><Số> (ví dụ C5):

* Chuẩn hóa chữ cái sang in hoa: ch = letter.upper().
* Chỉ số hàng (tính từ 0): row_idx = ord(ch) - ord("A") (với C -> 67 - 65 = 2).
* Chỉ số cột/ghế (tính từ 0): col_idx = int(number_str) - 1 (với 5 -> 5 - 1 = 4).
* Truy cập ô ghế trong danh sách 2 chiều: hall\[row_idx\]\[col_idx\] (ví dụ hall\[2\]\[4\]).

| Thao tác | Big-O theo R, C | Lý do |
| --- | --- | --- |
| Đặt ghế (book) / Hủy ghế (cancel) | $O(1)$ | Chuỗi tên ghế rất ngắn (hằng số ký tự), kiểm tra định dạng/biên và truy cập trực tiếp chỉ số hall\[r\]\[c\] mất thời gian không đổi theo $R$ và $C$. |
| Đếm ghế trống (free_count) | $O(R \cdot C)$ | Phải duyệt qua toàn bộ $R$ hàng và $C$ ghế mỗi hàng để đếm các ô "." và tính tổng $R \times C$. |
| Tìm khối ghế (find_block) | $O(R \cdot C)$ | Trường hợp xấu nhất (không có đủ $k$ ghế liền nhau) duyệt qua từng ô trên tối đa $R$ hàng, mỗi hàng quét một lượt qua $C$ ghế với biến đếm liên tiếp streak. |
