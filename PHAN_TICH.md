
# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem màn hình | Không cần nhập | In mã đơn, tên món và số đơn đang hiện trên màn hình | Nếu màn hình rỗng thì chỉ hiện 0/6 đơn |
| 2. Thêm đơn | Tên món dạng chuỗi | Tạo mã JB001, JB002..., thêm đơn vào cuối màn hình | Tên trống hoặc dài hơn 40 ký tự: báo "Tên món phải có từ 1 đến 40 ký tự". Nếu đủ 6 đơn, thông báo đơn cũ nhất rời màn hình |
| 3. Bếp làm xong đơn | Mã đơn dạng chuỗi | Xóa đơn tương ứng và trả về đơn vừa hoàn thành | Mã không tồn tại: báo "Đơn <mã> không có trên màn hình". Mã nhập chữ thường vẫn được chấp nhận |
| 4. Đo ba cách | Không cần nhập, dùng N = 1000, 2000, 4000 và m = 20000 | In bảng thời gian chạy của ba cách | Không có dữ liệu nhập từ người dùng |
| 5. Thoát | Lựa chọn 5 | In thông báo thoát và kết thúc chương trình | Lựa chọn khác 1-5: báo lỗi và quay lại menu |

### Các trường hợp đặc biệt

- Màn hình có 5 đơn, thêm đơn thứ 6: không có đơn nào rời màn hình.
- Màn hình có 6 đơn, thêm đơn thứ 7: đơn cũ nhất rời màn hình.
- Xóa một đơn bằng chức năng 3: màn hình còn 5 đơn, thêm đơn mới sẽ không đẩy đơn nào ra.
- Tên món chỉ chứa khoảng trắng: không hợp lệ sau khi chuẩn hóa.
- Tên món dài hơn 40 ký tự: không hợp lệ.
- Nhập mã `jb001`: chuẩn hóa thành `JB001` và tìm được đơn nếu đơn còn trên màn hình.
- Nhập mã không tồn tại: báo lỗi và chương trình tiếp tục chạy.
- N nhỏ hơn m: chỉ giữ N phần tử cuối cùng.
- N lớn hơn m: giữ tất cả m phần tử, đúng thứ tự ban đầu.

## 2. Luồng chương trình

### Khởi tạo

1. Gọi `make_board()` để tạo màn hình mẫu có 5 đơn.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.

### Chức năng 1: Xem màn hình

1. Duyệt các đơn trong `board.orders`.
2. In mã đơn và tên món.
3. In số lượng đơn đang hiện trên tổng số 6 đơn.

### Chức năng 2: Thêm đơn

1. Nhập tên món.
2. Gọi `add_order()`.
3. Chuẩn hóa tên món bằng `strip()`.
4. Kiểm tra độ dài từ 1 đến 40 ký tự.
5. Tăng số đơn đã cấp và tạo mã mới.
6. Nếu màn hình đã đầy, lưu đơn đầu tiên trước khi thêm.
7. Gọi `append()`. deque tự loại đơn cũ nhất khi đầy.
8. Trả về đơn mới và đơn bị loại (nếu có).
9. In thông báo thêm đơn và thông báo đơn rời màn hình nếu có.

### Chức năng 3: Bếp làm xong đơn

1. Nhập mã đơn.
2. Chuẩn hóa mã bằng `strip().upper()`.
3. Duyệt các đơn đang có.
4. Nếu tìm thấy mã, dùng `remove()` để xóa đơn.
5. Nếu không tìm thấy, báo lỗi bằng `ValueError`.
6. Trả về đơn vừa hoàn thành.

### Chức năng 4: Đo hiệu năng

1. Khởi tạo danh sách N = 1000, 2000, 4000.
2. Với từng N, đo thời gian của `keep_last_del()`.
3. Đo thời gian của `keep_last_slice()`.
4. Đo thời gian của `keep_last_deque()`.
5. Dùng cùng số lần thêm m = 20000.
6. In kết quả thành bảng.

### Chức năng 5: Thoát

1. In thông báo thoát.
2. Dùng `break` để kết thúc vòng lặp.

## 3. Ba cách giữ N phần tử gần nhất

Gọi N là số phần tử tối đa và m là số lần thêm.

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| del items[0] | O(N) khi danh sách đầy vì phải dịch chuyển phần tử | O(mN) |
| Cắt lát items[-n:] | O(N) vì tạo danh sách mới và sao chép tối đa N phần tử | O(mN) |
| deque(maxlen=N) | O(1) trung bình cho mỗi lần append | O(m) |

### Bảng số đo

Phiên bản Python: Python 3.10

Máy đo: Ghi cấu hình máy đang sử dụng.

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---:|---:|---:|
| 1.000 | Chạy thực tế | Chạy thực tế | Chạy thực tế |
| 2.000 | Chạy thực tế | Chạy thực tế | Chạy thực tế |
| 4.000 | Chạy thực tế | Chạy thực tế | Chạy thực tế |

### Nhận xét khi N tăng gấp đôi

- `del items[0]`: thời gian thường tăng vì phải dịch chuyển nhiều phần tử hơn.
- Cắt lát: thời gian thường tăng vì phải sao chép danh sách nhiều phần tử hơn.
- `deque(maxlen=N)`: thời gian thường ít thay đổi vì thao tác thêm có độ phức tạp O(1).
- Số đo thực tế có thể khác nhau tùy máy tính và môi trường chạy.

## 4. finish và kết luận

### Vì sao finish dùng remove trên deque vẫn chấp nhận được?

- `deque.remove(value)` tìm và xóa phần tử có giá trị tương ứng.
- Thao tác này có độ phức tạp O(N) do phải tìm phần tử.
- Tuy nhiên, màn hình bếp chỉ có tối đa 6 đơn.
- Vì vậy, số phần tử cần duyệt rất nhỏ và thời gian xử lý không đáng kể.

### Nếu N = 100.000 thì sao?

- `remove()` có thể phải duyệt đến 100.000 phần tử.
- Thao tác xóa có thể mất nhiều thời gian hơn.
- Nếu thường xuyên xóa theo mã ở vị trí bất kỳ, nên cân nhắc cấu trúc dữ liệu bổ sung để tra cứu nhanh.

### Kết luận cho Jollibee

Sử dụng `deque(maxlen=6)` là phù hợp vì màn hình chỉ cần hiển thị 6 đơn gần nhất.

Khi thêm đơn mới, deque tự động loại đơn cũ nhất nếu đã đầy. Không cần tự dịch chuyển hoặc xóa phần tử.

Khi bếp làm xong một đơn, dùng `remove()` là đủ vì số đơn tối đa chỉ là 6.

Vì vậy, deque vừa đơn giản, vừa đáp ứng đúng yêu cầu của màn hình bếp Jollibee.
