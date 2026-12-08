# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lệnh chờ | Lựa chọn 1 (str) | Mã, tài khoản, số tiền; tổng số lệnh và tổng tiền | Rỗng: Tổng: 0 lệnh, 0đ |
| Nhập lệnh | Tài khoản, số tiền (str) | Đã nhập LCxxxx: số tiền. Còn n lệnh chờ. | Lỗi: Số tài khoản phải gồm 13 chữ số; Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000 |
| Xử lý lệnh | k (str, chuyển thành int dương) | In từng lệnh đã xử lý và số lệnh còn lại | Lỗi: Số lệnh phải là số nguyên dương; Lỗi: Không có lệnh chờ xử lý. Nếu k > size thì xử lý hết |
| Đo so sánh | Lựa chọn 4 (str) | Bảng thời gian và bộ nhớ thực tế | Dựng dữ liệu ngoài thời gian đo, không thay đổi hàng đợi thật |
| Thoát | Lựa chọn 5 (str) | Agribank cảm ơn quý khách! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo OrderLine có head, tail, size, issued và thêm 4 lệnh mẫu.
2. Lặp menu, đọc lựa chọn. Nếu chọn 1, duyệt từ head, in từng lệnh và tổng tiền.
3. Nếu chọn 2, kiểm tra tài khoản 13 chữ số và số tiền nguyên trong khoảng cho phép. Chỉ khi hợp lệ mới tăng issued, tạo mã và thêm vào tail.
4. Nếu chọn 3, kiểm tra k nguyên dương và hàng đợi không rỗng. Lấy min(k, size) lệnh từ head theo FIFO.
5. Nếu chọn 4, dựng dữ liệu riêng, đo thời gian lấy hết phần tử và tính bộ nhớ bằng sys.getsizeof.
6. Nếu chọn 5, in lời cảm ơn và thoát. Dữ liệu sai thì báo lỗi và quay lại menu.

### Mã giả add_last

- Tạo node mới.
- Nếu tail rỗng: head = node; ngược lại: tail.next = node.
- tail = node; size tăng 1.

### Mã giả remove_first

- Nếu head rỗng: báo IndexError.
- Lưu giá trị head; head = head.next; size giảm 1.
- Nếu head rỗng: tail = None.
- Trả về giá trị đã lưu. Không giảm issued, nên mã không được dùng lại.

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | O(n) | O(1) | list phải dịch các phần tử còn lại; remove_first chỉ cập nhật liên kết |
| Lấy hết n phần tử | O(n²) | O(n) | list dịch tổng cộng n(n-1)/2 phần tử; danh sách liên kết thực hiện n lần O(1) |

add_last và submit có độ phức tạp O(1) theo số lệnh; pending_total là O(n); process là O(min(k, n)) và dùng bộ nhớ phụ O(min(k, n)) cho kết quả trả về.

Phiên bản Python, máy đo: Python 3.13.5, Linux x86_64 (môi trường chạy kiểm tra của ChatGPT). Trung bình 5 lần đo, dùng timeit.default_timer(), không tính thời gian dựng dữ liệu.

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 4,799 | 1,023 |
| 20.000 | 19,217 | 2,103 |
| 40.000 | 82,130 | 4,553 |

- Từ 10.000 lên 20.000: pop(0) tăng 4,00 lần; remove_first tăng 2,06 lần.
- Từ 20.000 lên 40.000: pop(0) tăng 4,27 lần; remove_first tăng 2,16 lần.
- Kết quả gần với lý thuyết: n gấp đôi thì O(n²) tăng khoảng 4 lần, O(n) tăng khoảng 2 lần.

## 4. Bộ nhớ

Công thức theo docstring, không tính bộ nhớ của giá trị lệnh:

- List: (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000 = 8 byte/phần tử.
- Node: sys.getsizeof(sample) + sys.getsizeof(sample.__dict__) = 136 byte/node sau khi dựng dữ liệu đo.
- Node tốn hơn vì có đối tượng Python, từ điển thuộc tính value và next; ô list chỉ lưu tham chiếu.
- Với 40.000 lệnh: list khoảng 320.000 byte; node khoảng 5.440.000 byte.
- Chênh lệch: (136 - 8) × 40.000 / 1024 = 5.000 KiB.

Đây là ước lượng theo công thức đề bài, không phải toàn bộ bộ nhớ tiến trình. Số liệu có thể khác theo phiên bản Python và máy chạy. Chạy chức năng 4 trên máy cá nhân để lấy số liệu của máy đó.

## 5. Kết luận

Agribank nên sử dụng danh sách liên kết đơn có head, tail, size để xử lý FIFO. Tuy tốn thêm bộ nhớ, việc thêm cuối và lấy đầu đều O(1), giúp xử lý hàng chục nghìn lệnh nhanh hơn list dùng pop(0). Tại 40.000 phần tử, phép đo cho thấy remove_first nhanh hơn khoảng 18 lần. issued được giữ độc lập với size để tránh dùng lại mã lệnh.
