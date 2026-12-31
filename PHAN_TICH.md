# Phân tích và thiết kế nhập lô mã đơn

## 1. Input / Output

| Chức năng | Đầu vào | Đầu ra | Trường hợp biên |
|---|---|---|---|
| Xem mã | Chọn 1 | Danh sách mã và tổng số | Vị trí đếm từ 1 |
| Kiểm tra lô | Chọn 2, chuỗi mã cách nhau bằng dấu phẩy | Không lặp hoặc hai vị trí của lần lặp đầu | Chuẩn hóa chữ hoa và khoảng trắng |
| Nhập lô | Chọn 3, chuỗi mã | Số thêm, số bỏ và danh sách mã bỏ | Bỏ mã có sẵn và mã lặp trong lô |
| Tra mã | Chọn 4, một mã | Vị trí hoặc Chưa có mã | Mã sai báo lỗi |
| Thoát | Chọn 5 | Tổng số mã và Tạm biệt! | Dừng menu |

Lô trống báo “Lỗi: Lô không có mã nào”. Mã sai báo “Lỗi: Mã đơn không hợp lệ: <chuỗi>”. Kiểm tra và chuẩn hóa cả lô trước khi nhập để lô sai không làm thay đổi hệ thống. Lựa chọn menu sai được báo rồi quay lại menu.

## 2. Luồng chương trình

Tạo stock, known và positions → in menu → đọc lựa chọn. Với kiểm tra hoặc nhập lô, tách theo dấu phẩy, bỏ phần rỗng và chuẩn hóa tất cả mã. Nếu sai thì báo lỗi và quay lại. Nếu nhập thành công, cập nhật known và vị trí của mã mới. Tra mã bằng positions. Chọn 5 thì in tổng và dừng.

## 3. first_duplicate

B1. Tạo từ điển seen rỗng.
B2. Duyệt từng mã với vị trí từ 1.
B3. Nếu mã đã có trong seen, trả vị trí đầu và vị trí hiện tại.
B4. Nếu chưa có, lưu vị trí rồi tiếp tục.
B5. Hết danh sách thì trả None.

Lưu đồ dạng văn bản

Bắt đầu → tạo seen → còn mã?
Không → trả None
Có → lấy mã và vị trí → mã đã có?
Có → trả hai vị trí
Không → lưu vị trí → quay lại kiểm tra còn mã

| Mã thứ | Mã | Đã gặp chưa? | seen sau bước |
|---:|---|---|---|
| 1 | AH000201 | Chưa | 201:1 |
| 2 | AH000202 | Chưa | 201:1, 202:2 |
| 3 | AH000203 | Chưa | 201:1, 202:2, 203:3 |
| 4 | AH000202 | Có, ở vị trí 2 | Không đổi, trả (2, 4) |

Bảng viết ngắn mã bằng ba chữ số cuối. Mã thứ 5 không được xét vì đã gặp lần lặp đầu tiên.

## 4. Ba cấu trúc song song

stock là list giữ thứ tự nhập để hiển thị. known là set để hỏi mã đã có chưa. positions là dict ánh xạ mã đến vị trí đếm từ 1 để tra nhanh. Khi thêm mã mới phải cập nhật cả ba. Mã bị bỏ không làm thay đổi chúng. first_duplicate dùng seen riêng cho từng lô.

## 5. Số phép so và Big-O

Với 200.000 mã khác nhau, cách so từng cặp cần 200.000 × 199.999 / 2 = 19.999.900.000 phép so. Dùng bảng băm, kiểm tra lô n mã tốn O(n) trung bình và O(n) bộ nhớ. Nếu stock có m mã, nhập theo cách tra list có thể tốn O(nm + n²), còn dùng known đã dựng sẵn tốn O(n) trung bình. Tra một mã bằng list tốn O(m), bằng positions tốn O(1) trung bình. Dựng hai cấu trúc tra cứu ban đầu tốn O(m).
