# PHÂN TÍCH VÀ THIẾT KẾ HIGHLANDS MEMBERSHIP CLI

## 1. Input / Output

### Chức năng 1: Xem lịch sử và điểm

- Input: Danh sách hóa đơn.
- Output: Danh sách hóa đơn, tổng điểm và hạng thẻ.
- Danh sách rỗng: In "Chưa có hóa đơn nào."
- Hóa đơn dưới 10.000đ: 0 điểm.
- Hóa đơn 10.000đ: 1 điểm.

### Chức năng 2: Thêm hóa đơn

- Input: Số tiền hóa đơn.
- Output: Thêm hóa đơn vào cuối danh sách và tính điểm mới.
- Số tiền từ 1.000 đến 5.000.000: Hợp lệ.
- Ngoài khoảng hoặc không phải số nguyên: Báo lỗi.

### Chức năng 3: Đếm hóa đơn lớn

- Input: Ngưỡng tiền.
- Output: Số hóa đơn có giá trị lớn hơn hoặc bằng ngưỡng.
- Ngưỡng phải là số nguyên dương.
- Ngưỡng sai: Báo lỗi.
- Danh sách rỗng: Kết quả 0.

### Chức năng 4: Hóa đơn lớn nhất

- Input: Danh sách hóa đơn.
- Output: Giá trị hóa đơn lớn nhất.
- Danh sách rỗng: Trả về None và in "Chưa có hóa đơn nào."

### Chức năng 5: Thoát

- Input: Lựa chọn 5.
- Output: Cảm ơn quý khách. Hẹn gặp lại!

### Menu sai

- Input: Số ngoài 1-5 hoặc ký tự không hợp lệ.
- Output: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 2. Thiết kế đệ quy

### Hàm total_points(bills)

Trường hợp cơ sở:

- Nếu danh sách rỗng thì trả về 0.

Bước đệ quy:

- Lấy hóa đơn đầu tiên chia nguyên cho 10.000.
- Cộng với tổng điểm của danh sách còn lại.

Công thức:
total_points(bills) = bills[0] // 10000 + total_points(bills[1:])

Điều kiện dừng:

- Mỗi lần gọi bỏ một phần tử.
- Khi danh sách rỗng thì kết thúc.

### Hàm count_big(bills, threshold)

Trường hợp cơ sở:

- Nếu danh sách rỗng thì trả về 0.

Bước đệ quy:

- Kiểm tra hóa đơn đầu tiên có lớn hơn hoặc bằng ngưỡng không.
- Nếu đúng cộng 1, nếu sai cộng 0.
- Gọi đệ quy với phần còn lại.

Điều kiện dừng:

- Danh sách giảm dần một phần tử sau mỗi lần gọi.

### Hàm largest(bills)

Trường hợp cơ sở:

- Danh sách rỗng trả về None.
- Danh sách có một phần tử trả về phần tử đó.

Bước đệ quy:

- Tìm giá trị lớn nhất của phần còn lại.
- So sánh với phần tử đầu tiên.
- Trả về giá trị lớn hơn.

Điều kiện dừng:

- Danh sách giảm dần cho đến khi còn một phần tử hoặc rỗng.

## 3. Chuỗi lời gọi total_points

Với danh sách:
[45000, 120000, 59000]

total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm

## 4. Trường hợp 5.000 hóa đơn

Nếu có 5.000 hóa đơn, các hàm đệ quy có thể vượt giới hạn độ sâu đệ quy mặc định của Python.

Python thường giới hạn khoảng 1.000 lần gọi đệ quy.

Kết quả có thể xuất hiện lỗi RecursionError.

Nguyên nhân:

- Mỗi lần gọi hàm tạo một khung thực thi mới.
- Danh sách lớn khiến số lần gọi tăng lên.
- Khi vượt giới hạn, Python dừng chương trình.

Giải pháp thực tế:

- Sử dụng vòng lặp hoặc thuật toán khác.
- Trong bài tập này vẫn sử dụng đệ quy theo yêu cầu.

## 5. Luồng chương trình

1. Khởi tạo danh sách hóa đơn.
2. Hiển thị menu.
3. Nhận lựa chọn.
4. Nếu chọn 1: Hiển thị lịch sử và điểm.
5. Nếu chọn 2: Nhập và kiểm tra hóa đơn.
6. Nếu chọn 3: Nhập ngưỡng và đếm hóa đơn.
7. Nếu chọn 4: Tìm hóa đơn lớn nhất.
8. Nếu chọn 5: Thoát chương trình.
9. Nếu nhập sai: Thông báo lỗi và quay lại menu.
