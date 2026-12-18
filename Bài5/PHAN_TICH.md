# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1 |Không |Hiển thị danh sách |Không |
|2|Str, Int|Xác nhận đưa vào hàng đợi|Sai định dạng mã, sdt , trùng mã, tiền <= 0|
|3|Không|Thông tin đầu tiên được lấy ra|Hàng đợi rỗng|
|4|Không|Thời gian và bộ nhớ của list, deque|Lỗi kích thước|
|5|Không|Thông báo thoát chương trình|Không|


## 2. Luồng chương trình
Khởi tạo hàng đợi rỗng, đi vào vòng lặp hiển thị menu 5 chức năng và chờ người dùng nhập lựa chọn:

1. Xem hàng đợi: kiểm tra hàng đợi có phần tử không, nếu rỗng thì báo không có yêu cầu chờ, nếu có thì duyệt từ đầu đến cuối theo thứ tự FIFO và in từng yêu cầu

2. Gửi yêu cầu: nhận mã yêu cầu, số điện thoại và số tiền, kiểm tra hợp lệ; đạt thì đẩy vào cuối hàng đợi và báo thành công, sai thì báo lỗi và giữ nguyên hàng đợi

3. Xử lý yêu cầu: kiểm tra hàng đợi có rỗng không; nếu rỗng thì báo lỗi, nếu có thì lấy phần tử ở đầu hàng đợi ra xử lý, cập nhật trạng thái và in thông tin yêu cầu

4. Đo ba cách cài hàng đợi: chạy bài đo hiệu năng độc lập trên list, LinkedQueue và deque , in bảng kết quả rồi quay lại menu

5. Thoát: in thông báo kết thúc phiên làm việc, thoát vòng lặp và dừng chương trình

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | O(1) | O(n^2)|
| LinkedQueue | O(1) | O(n) |
| deque.popleft | O(1) | O(n)|

Phiên bản Python, máy đo:

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 |50,94 |14,94 |1,89 |
| 40.000 |207,48 |17,8 |3,11 |
| 80.000 |800,97 |35,52 |6,68 |

## 4. Bộ nhớ
Độ phức tạp chung: Cả ba cách đều tốn bộ nhớ tuyến tính O(n) theo số yêu cầu đang nằm trong hàng đợi
- list: Lưu mảng con trỏ liên tục; khi gọi pop(0) liên tục, vùng nhớ cũ không co lại ngay nên dễ phát sinh độ trễ và phân mảnh tạm thời khi xả hàng lớn
- LinkedQueue: Mỗi phần tử phải bọc thêm node chứa con trỏ liên kết nên chi phí bộ nhớ trên mỗi yêu cầu cao hơn
- deque: Cấp phát theo từng khối cố định ở tầng C nên gọn và ổn định hơn LinkedQueue, đồng thời đo bộ nhớ trực tiếp 

## 5. Kết luận
- Chọn collections.deque làm cấu trúc chính cho hàng đợi thanh toán MoMo vì thao tác lấy đầu O(1), xả toàn bộ hàng đợi O(n) và chi phí bộ nhớ hợp lý
- Giữ list.pop(0) và LinkedQueue trong chức năng đo chỉ để đối chứng hiệu năng trong tài liệu thiết kế