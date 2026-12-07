c1.
parse_hour(text):
    input: chuỗi thời gian: "HH:MM" 
    output: giờ dạng số nguyên hợp lệ, ngược lại trả về None
    nếu input "09:05" thì output "9" còn input "24:10" thì output sẽ trả về None
count_by_hour(times)
    input: danh sách các chuỗi thời gian
    output: bộ gồm list 24 số đếm và số dòng lỗi
    khi có dòng lỗi thì dòng đó sẽ đc bỏ qua và tăng số dòng lỗi lên 1
peak_hour_message(times)
    input: danh sách các chuỗi thời gian
    output: thông báo giờ cao điểm, số đơn và số dòng lỗi
    nếu không có đơn hợp lệ thì thông báo chưa có đơn hàng hợp lệ

c2.
tạo danh sách gồm 24 phần tử, mỗi phần tử tương ứng với một giờ trong ngày
đơn hàng từ 20:00 đến 20:59 được đếm vào vị trí 20
đơn hàng từ 00:00 đến 00:59 được đếm vào vị trí 0
mỗi khi đọc được một thời gian hợp lệ, tăng giá trị tại vị trí tương ứng lên 1
nếu có nhiều giờ có số đơn cao nhất bằng nhau, chọn giờ sớm hơn
ví dụ: giờ 8 và giờ 13 cùng có 2 đơn thì chọn giờ 8
danh sách đếm luôn có 24 phần tử, không phụ thuộc vào số lượng đơn hàng nên bộ nhớ phụ là o(1)

vd: nếu có 3 đơn hàng được đặt trong khoảng 20:00–20:59 thì giá trị tại vị trí 20 sẽ bằng 3, các đơn hàng thuộc giờ khác được đếm vào vị trí tương ứng của chúng

c3.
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

c4.
tạo danh sách đếm gồm 24 phần tử và biến đếm số dòng lỗi
duyệt danh sách thời gian một lần, sử dụng parse_hour để kiểm tra từng dòng
nếu thời gian hợp lệ thì tăng số đơn tại giờ tương ứng
nếu thời gian không hợp lệ thì tăng số dòng lỗi
nếu không có đơn hàng hợp lệ, trả về thông báo chưa có đơn hàng hợp lệ
nếu có đơn hợp lệ, duyệt 24 ô đếm để tìm giờ có nhiều đơn nhất
chỉ cập nhật giờ cao điểm khi số đơn lớn hơn số đơn của giờ đang được chọn
để bảo đảm chọn giờ sớm hơn khi số đơn bằng nhau, duyệt các giờ từ 0 đến 23 và chỉ cập nhật khi số đơn lớn hơn, không cập nhật khi bằng nhau

cách làm này giúp xử lý trường hợp có nhiều giờ cùng đạt số đơn cao nhất mà không cần sắp xếp danh sách. việc duyệt 24 ô đếm có thời gian cố định, vì vậy không làm tăng độ phức tạp theo số lượng đơn hàng

c5.
duyệt danh sách 24 giờ để tìm giờ có số đơn ít nhất
chỉ xét các giờ có ít nhất một đơn hàng, tránh chọn giờ không có đơn
nếu nhiều giờ có cùng số đơn thấp nhất thì chọn giờ sớm hơn
nếu không có đơn hàng hợp lệ thì trả về thông báo phù hợp
không cần tạo thêm danh sách, nên bộ nhớ phụ vẫn là o(1)

ví dụ: nếu giờ 2 và giờ 5 đều có 1 đơn, thì chọn giờ 2 vì đây là giờ sớm hơn, việc chỉ xét các giờ có đơn giúp kết quả thể hiện giờ có đơn hàng ít nhất, thay vì luôn chọn một giờ không có đơn

c6.
parse_hour: O(1), vì chuỗi thời gian có định dạng cố định gồm 5 ký tự
count_by_hour: O(n), vì cần duyệt danh sách thời gian một lần
peak_hour_message: O(n), vì thực hiện việc đếm đơn và duyệt 24 giờ để tìm giờ cao điểm
bộ nhớ phụ: O(1), vì danh sách đếm luôn có 24 phần tử và các biến phụ không tăng theo số lượng đơn hàng
so với cách sắp xếp danh sách thời gian, cách đếm theo 24 giờ có thời gian O(n) và không cần bộ nhớ phụ tăng theo số đơn hàng, nếu sắp xếp toàn bộ danh sách, thời gian thường là O(n log n) và cần lưu danh sách các giá trị để sắp xếp, tương ứng bộ nhớ phụ O(n)
vì bài toán chỉ cần biết số đơn theo từng giờ, không cần thứ tự chính xác của từng đơn hàng, nên cách đếm bằng 24 phần tử phù hợp và tiết kiệm tài nguyên hơn

