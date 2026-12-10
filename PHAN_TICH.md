# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp đặc biệt |
|---|---|---|---|
| Xem thông báo mới nhất | Số lượng k | Danh sách thông báo | k sai thì báo lỗi, k lớn hơn size thì lấy hết, bảng rỗng trả về [] |
| Thêm thông báo | Chuỗi nội dung | Thông báo thêm thành công và số lượng hiện tại | Nội dung trống hoặc dài hơn 60 ký tự thì báo lỗi |
| Xem theo thứ tự | Số thứ tự i | Nội dung thông báo thứ i | Báo lỗi nếu i nằm ngoài 1 đến size |
| Đo so sánh | Lựa chọn 1 hoặc 2 | Bảng thời gian thực hiện | Báo lỗi nếu chọn sai |
| Thoát | Số 5 | Lời cảm ơn và thoát | Nhập sai menu thì báo lỗi |

## 2. Luồng chương trình

- Khởi tạo 5 thông báo mẫu
- Hiển thị menu cho người dùng lựa chọn
- Chọn 1: Nhập k và lấy k thông báo từ head
- Chọn 2: Kiểm tra nội dung rồi thêm vào đầu
- Chọn 3: Nhập thứ tự i và lấy thông báo tại vị trí i - 1
- Chọn 4: Chọn phép đo và in kết quả
- Chọn 5: Kết thúc chương trình
- Nếu nhập sai thì báo lỗi và hiển thị lại menu

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n) | O(1) | List phải dịch các phần tử, còn danh sách liên kết chỉ cần đổi head |
| Đọc vị trí i | O(1) | O(n) | List truy cập trực tiếp, danh sách liên kết phải duyệt từ head |

Khi thêm n phần tử vào đầu, list có độ phức tạp O(n²), còn danh sách liên kết là O(n)

Khi đọc 200 vị trí cố định, list có độ phức tạp O(1) theo n, còn danh sách liên kết là O(n)

## 4. Số đo trên máy bạn
- Python: 3.13.13
- Máy đo: MacBook Air M5
- Sử dụng timeit để đo thời gian

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---:|---:|---:|
| Thêm vào đầu | 10000 | 30.42 | 1.78 |
| Thêm vào đầu | 20000 | 59.38 | 1.76 |
| Thêm vào đầu | 40000 | 197.44 | 3.60 |
| Đọc vị trí | 2000 | 0.01 | 6.54 |
| Đọc vị trí | 4000 | 0.01 | 10.84 |
| Đọc vị trí | 8000 | 0.02 | 15.04 |

Tỷ lệ khi n tăng gấp đôi:

| Phép đo | n | list | Danh sách liên kết |
|---|---|---|---|
| Thêm vào đầu | 10000 - 20000 | 1.95 lần | 0.99 lần |
| Thêm vào đầu | 20000 - 40000 | 3.33 lần | 2.05 lần |
| Đọc vị trí | 2000 - 4000 | 1 lần | 1.66 lần |
| Đọc vị trí | 4000 - 8000 | 2 lần | 1.39 lần |

Nhận xét:
- Khi thêm vào đầu, list chậm hơn danh sách liên kết
- Khi đọc theo vị trí, list nhanh hơn vì không cần duyệt từng node
- Kết quả chưa tăng đúng tỷ lệ lý thuyết do sai số khi đo và làm tròn, nhưng xu hướng chung phù hợp với Big-O
- Phép đo đọc vị trí không tính thời gian tạo dữ liệu

## 5. Kết luận

Theo kết quả đo, màn hình thông báo mới nhất của Tiki nên dùng danh sách liên kết vì thêm vào đầu nhanh hơn

Nếu thường xuyên xem thông báo theo vị trí thì nên dùng list vì có thể truy cập trực tiếp mà không cần duyệt