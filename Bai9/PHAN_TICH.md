1. Input / Output
Hàm	                      | Đầu vào (kiểu dữ liệu)	       |   Trả về khi hợp lệ	                         |   Trả về trong các bẫy
parse_hour(text)		  |	chuỗi thời gian "HH:MM"        |  giờ dạng số nguyên                             |   None
count_by_hour(times)	  | danh sách các chuỗi thời gian  | bộ gồm list 24 số đếm và số dòng lỗi            |   bỏ qua dòng lỗi và tăng số dòng lỗi lên 1
peak_hour_message(times)  | danh sách các chuỗi thời gian  | thông báo giờ cao điểm, số đơn và số dòng lỗi   |   thông báo chưa có đơn hàng hợp lệ

2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử
tạo danh sách gồm 24 phần tử, mỗi phần tử tương ứng với một giờ trong ngày
giờ     |  số đơn
9       |    1
13      |    2
20      |    3
21      |    2

đơn hàng từ 20:00 đến 20:59 được đếm vào vị trí 20
đơn hàng từ 00:00 đến 00:59 được đếm vào vị trí 0
danh sách đếm luôn có 24 phần tử, không phụ thuộc vào số lượng đơn hàng nên bộ nhớ phụ là O(1)
mỗi khi đọc được một thời gian hợp lệ, tăng giá trị tại vị trí tương ứng lên 1
nếu có nhiều giờ có số đơn cao nhất bằng nhau, chọn giờ sớm hơn
ví dụ: giờ 8 và giờ 13 cùng có 2 đơn thì chọn giờ 8

3. Các bước kiểm tra trong parse_hour
hàm parse_hour kiểm tra lần lượt:
1.xóa khoảng trắng ở hai đầu chuỗi bằng strip()
2.kiểm tra chuỗi có đúng 5 ký tự không
3.kiểm tra ký tự ở vị trí thứ 2 có phải dấu : không
4.kiểm tra hai ký tự giờ và hai ký tự phút có phải chữ số không
5.chuyển phần giờ và phút thành số nguyên
6.kiểm tra giờ nằm trong khoảng từ 0 đến 23
7.kiểm tra phút nằm trong khoảng từ 0 đến 59

nếu tất cả điều kiện đều hợp lệ thì trả về giờ, ngược lại trả về None
cần kiểm tra độ dài, dấu : và các ký tự trước khi gọi int() để tránh chuyển đổi chuỗi sai định dạng gây lỗi ValueError, làm chương trình dừng, việc kiểm tra trước cũng giúp loại bỏ các chuỗi thiếu số 0 ở đầu như 9:05

trường hợp kiểm tra
"20:15" trả về 20
"24:10" trả về None vì giờ vượt quá phạm vi
"9:05"  trả về None vì chuỗi không đủ 5 ký tự
"ab:cd" trả về None vì giờ và phút không phải chữ số

4. Mã giả của peak_hour_message
tạo danh sách đếm gồm 24 phần tử và biến đếm số dòng lỗi
duyệt danh sách thời gian một lần, sử dụng parse_hour để kiểm tra từng dòng
nếu thời gian hợp lệ thì tăng số đơn tại giờ tương ứng
nếu thời gian không hợp lệ thì tăng số dòng lỗi
nếu không có đơn hàng hợp lệ, trả về thông báo chưa có đơn hàng hợp lệ
nếu có đơn hợp lệ, duyệt 24 ô đếm để tìm giờ có nhiều đơn nhất
chỉ cập nhật giờ cao điểm khi số đơn lớn hơn số đơn của giờ đang được chọn
để bảo đảm chọn giờ sớm hơn khi số đơn bằng nhau, duyệt các giờ từ 0 đến 23 và chỉ cập nhật khi số đơn lớn hơn, không cập nhật khi bằng nhau

cách làm này giúp xử lý trường hợp có nhiều giờ cùng đạt số đơn cao nhất mà không cần sắp xếp danh sách. việc duyệt 24 ô đếm có thời gian cố định, vì vậy không làm tăng độ phức tạp theo số lượng đơn hàng

5. Độ phức tạp
Hàm	               |    Thời gian	|  Bộ nhớ phụ
parse_hour	       |        O(1)	|    O(1)
count_by_hour	   |        O(n)	|    O(1)
peak_hour_message  |     	O(n)	|    O(1)

So với cách lưu tất cả rồi mới sắp xếp:
cách đếm theo 24 giờ có thời gian O(n) và bộ nhớ phụ O(1).
nếu sắp xếp toàn bộ danh sách, thời gian thường là O(n log n) và cần bộ nhớ phụ O(n) để lưu danh sách các giá trị
không cần tạo thêm danh sách, nên bộ nhớ phụ vẫn là (1)
không cần thứ tự chính xác của từng đơn hàng, nên các đếm bằng 24 phần tử phù hợp và tiết kiệm tài nguyên 

6. Thêm khung giờ vắng nhất
khung giờ vắng nhất được xác định bằng cách duyệt 24 ô đếm:
nếu không có đơn hàng hợp lệ thì trả về thông báo chưa có đơn hàng hợp lệ
chỉ xét các giờ có ít nhất một đơn hàng, tránh chọn giờ không có đơn
tìm giờ có số đơn ít nhất
nếu nhiều giờ có cùng số đơn thấp nhất thì chọn giờ sớm hơn
không cần tạo thêm danh sách nên bộ nhớ phụ vẫn là O(1)

khung giờ vắng nhất là 09:00 tới 09:59 (1 đơn)

ví dụ: nếu giờ 2 và giờ 5 đều có 1 đơn, thì chọn giờ 2 vì đây là giờ sớm hơn, nếu chỉ xét các giờ có đơn giúp kết quả thể hiện giờ có đơn hàng ít nhất, thay vì luôn chọn một giờ không có đơn
độ phức tạp khi tìm khung giờ vắng nhất là O(1) vì chỉ duyệt 24 ô đếm; bộ nhớ phụ là O(1)
