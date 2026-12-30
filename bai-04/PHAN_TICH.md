# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem các mã đã nhập | Không có | In từng mã theo số thứ tự từ 1, cuối cùng in `Có N mã` | Không có mã thì in `Có 0 mã` |
| Kiểm tra lô | Chuỗi mã đơn, cách nhau bởi dấu phẩy | `Lô N mã: không có mã lặp` hoặc thông báo vị trí mã lặp đầu tiên | Lô rỗng: `Lỗi: Lô không có mã nào`; mã sai: `Lỗi: Mã đơn không hợp lệ: <mã>` |
| Nhập lô | Chuỗi mã đơn, cách nhau bởi dấu phẩy | `Đã nhập A mã, bỏ B mã trùng`; nếu có mã bị bỏ thì in thêm danh sách mã bị bỏ | Lô rỗng hoặc có mã sai: in `Lỗi: ...`, không nhập mã nào |
| Tra một mã | Một chuỗi mã đơn | `Mã <mã> ở vị trí I` hoặc `Chưa có mã <mã>` | Mã sai: `Lỗi: Mã đơn không hợp lệ: <mã>` |
| Thoát | Lựa chọn 5 | `Hệ thống có N mã. Tạm biệt!` | Không có |
| Nhập lựa chọn khác | Chuỗi lựa chọn không thuộc 1 đến 5 | Không có | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Quy tắc xử lý dữ liệu

- Mã đơn hợp lệ có dạng `AH` theo sau bởi 6 chữ số.
- Mã được chuẩn hóa bằng cách bỏ khoảng trắng đầu cuối và chuyển thành chữ hoa.
- Các mã cách nhau bằng dấu phẩy.
- Vị trí mã được tính từ 1.
- Mã đã tồn tại hoặc bị lặp trong cùng lô chỉ được giữ một lần khi nhập.
- Nếu lô có mã sai, toàn bộ lô không được nhập.

## 2. Luồng chương trình

### Khởi tạo

1. Gọi `make_stock()` để lấy danh sách 5 mã đã có.
2. Tạo tập `known` từ `stock` để kiểm tra mã đã tồn tại.
3. Tạo từ điển `positions`, lưu mã và vị trí tương ứng trong hệ thống.
4. Hiển thị menu chính.

### Xử lý menu

**Chức năng 1 – Xem các mã đã nhập**

1. Duyệt danh sách `stock`.
2. In số thứ tự và mã đơn.
3. In tổng số mã hiện có.

**Chức năng 2 – Kiểm tra lô**

1. Nhập chuỗi mã.
2. Gọi `parse_batch()` để tách và chuẩn hóa mã.
3. Gọi `first_duplicate()` để tìm lần lặp đầu tiên.
4. Nếu không có mã lặp, in thông báo không có mã lặp.
5. Nếu có mã lặp, in vị trí lần đầu và vị trí lặp.

**Chức năng 3 – Nhập lô**

1. Nhập chuỗi mã.
2. Gọi `parse_batch()` để kiểm tra và chuẩn hóa toàn bộ mã.
3. Nếu có mã sai, báo lỗi và không nhập mã nào.
4. Lưu độ dài `stock` trước khi nhập.
5. Gọi `import_batch()` để thêm mã mới và ghi nhận mã bị bỏ.
6. Cập nhật `positions` cho những mã vừa thêm.
7. In số mã đã nhập, số mã bị bỏ và danh sách mã bị bỏ nếu có.

**Chức năng 4 – Tra một mã**

1. Nhập mã cần tra.
2. Chuẩn hóa mã bằng `normalize()`.
3. Gọi `position_of()` để tra trong từ điển `positions`.
4. Nếu tìm thấy, in vị trí mã.
5. Nếu không tìm thấy, in thông báo chưa có mã.

**Chức năng 5 – Thoát**

1. In tổng số mã trong hệ thống.
2. In lời chào tạm biệt.
3. Kết thúc vòng lặp menu.

### Mã giả

```text
stock = make_stock()
known = set(stock)
positions = tạo từ điển mã và vị trí

LẶP:
    Hiển thị menu
    Nhập lựa chọn

    NẾU lựa chọn = 1:
        In danh sách stock

    NẾU lựa chọn = 2:
        Nhập lô
        Chuẩn hóa lô
        Tìm mã lặp đầu tiên
        In kết quả

    NẾU lựa chọn = 3:
        Nhập lô
        Chuẩn hóa toàn bộ lô
        Lưu độ dài stock cũ
        Nhập các mã chưa tồn tại
        Cập nhật positions cho mã mới
        In kết quả

    NẾU lựa chọn = 4:
        Nhập mã
        Chuẩn hóa mã
        Tra positions
        In vị trí hoặc thông báo chưa có

    NẾU lựa chọn = 5:
        In tổng số mã
        Kết thúc

    NẾU lựa chọn không hợp lệ:
        In thông báo lỗi
```

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

### Các bước thực hiện first_duplicate

- **B1:** Tạo từ điển rỗng `first_positions` để lưu vị trí xuất hiện đầu tiên của từng mã.
- **B2:** Duyệt danh sách `codes` từ trái sang phải, vị trí bắt đầu từ 1.
- **B3:** Kiểm tra mã hiện tại đã có trong từ điển chưa.
- **B4:** Nếu đã có, trả về vị trí xuất hiện đầu tiên và vị trí hiện tại.
- **B5:** Nếu chưa có, lưu mã cùng vị trí hiện tại vào từ điển.
- **B6:** Nếu duyệt hết danh sách mà không gặp mã lặp, trả về `None`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Tạo từ điển first_positions rỗng"]
    B --> C["Duyệt mã tiếp theo"]
    C --> D{"Còn mã không?"}
    D -- Không --> E["Trả về None"]
    D -- Có --> F{"Mã đã có trong từ điển?"}
    F -- Có --> G["Trả về vị trí đầu tiên và vị trí hiện tại"]
    F -- Không --> H["Lưu mã và vị trí vào từ điển"]
    H --> C
    E --> I([Kết thúc])
    G --> I
```

### Chạy tay với lô 201, 202, 203, 202, 201

Dữ liệu sau chuẩn hóa:

```text
AH000201, AH000202, AH000203, AH000202, AH000201
```

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | AH000201 | Chưa | `{"AH000201": 1}` |
| 2 | AH000202 | Chưa | `{"AH000201": 1, "AH000202": 2}` |
| 3 | AH000203 | Chưa | `{"AH000201": 1, "AH000202": 2, "AH000203": 3}` |
| 4 | AH000202 | Rồi, vị trí 2 | Dừng, trả về `(2, 4)` |

Kết quả:

```text
Lô 5 mã: mã thứ 4 lặp lại mã thứ 2 (AH000202)
```

Mặc dù mã thứ 5 cũng bị lặp, chương trình dừng ngay khi phát hiện mã thứ 4 vì đây là lần lặp đầu tiên gặp khi duyệt từ trái sang phải.

## 4. Ba cấu trúc dữ liệu song song

Chương trình sử dụng ba cấu trúc dữ liệu để phục vụ ba mục đích khác nhau.

| Cấu trúc | Nội dung lưu trữ | Dùng để trả lời câu hỏi nào? | Khi nào cập nhật? |
|---|---|---|---|
| `stock` (list) | Danh sách mã đơn theo thứ tự nhập | Mã nào đã nhập và thứ tự của chúng khi hiển thị? | Thêm mã mới vào cuối danh sách |
| `known` (set) | Các mã đã có trong hệ thống | Mã này đã tồn tại chưa? | Thêm mã mới ngay khi thêm vào `stock` |
| `positions` (dict) | Cặp mã đơn và số thứ tự | Mã này nằm ở vị trí nào? | Ghi vị trí cho mã mới sau khi thêm vào `stock` |

### Vì sao cần giữ cả ba cấu trúc?

- `stock` giữ nguyên thứ tự nhập để hiển thị danh sách đúng yêu cầu.
- `known` giúp kiểm tra mã tồn tại nhanh bằng bảng băm, không cần duyệt toàn bộ danh sách.
- `positions` giúp tra vị trí mã trực tiếp bằng khóa, không cần tìm kiếm tuần tự.

Ba cấu trúc phải được cập nhật đồng bộ khi thêm mã mới.

Ví dụ:

Ban đầu:

```text
stock = ["AH000101", "AH000102"]
known = {"AH000101", "AH000102"}
positions = {
    "AH000101": 1,
    "AH000102": 2
}
```

Sau khi thêm `AH000103`:

```text
stock = ["AH000101", "AH000102", "AH000103"]

known = {
    "AH000101",
    "AH000102",
    "AH000103"
}

positions = {
    "AH000101": 1,
    "AH000102": 2,
    "AH000103": 3
}
```

Nếu chỉ dùng list, việc kiểm tra mã đã tồn tại và tra vị trí đều phải duyệt danh sách. Sử dụng thêm set và dict giúp giảm thời gian xử lý khi số lượng mã lớn.

## 5. Số phép so và Big-O

### Số phép so của bản cũ

Bản cũ so sánh từng mã với tất cả mã đứng trước.

Với lô 200.000 mã không lặp:

```text
Số phép so = 199.999 + 199.998 + ... + 2 + 1
```

Công thức:

\[
\frac{n(n-1)}{2}
\]

Thay \(n = 200.000\):

\[
\frac{200.000 \times 199.999}{2}
= 19.999.900.000
\]

Như vậy, bản cũ cần **19.999.900.000 phép so sánh** trong trường hợp lô không có mã lặp.

### So sánh độ phức tạp

| Chức năng | Cách cũ | Cách mới dùng bảng băm |
|---|---|---|
| Kiểm tra mã lặp trong lô | \(O(n^2)\) | \(O(n)\) trung bình |
| Nhập lô và kiểm tra trùng | \(O(nm+n^2)\) | \(O(n)\) trung bình |
| Tra một mã | \(O(m)\) | \(O(1)\) trung bình |

Trong đó:

- \(n\): số mã trong lô cần xử lý.
- \(m\): số mã đã có trong hệ thống.
- \(O(n^2)\): so sánh lặp lại giữa các mã trong lô.
- \(O(n)\): duyệt lô một lần, mỗi lần tra cứu hoặc thêm vào set trung bình mất \(O(1)\).
- \(O(1)\): tra cứu trực tiếp bằng khóa trong từ điển, trung bình.

### Kết luận

Sử dụng bảng băm thông qua `set` và `dict` giúp chương trình xử lý lô mã lớn nhanh hơn đáng kể so với cách duyệt và so sánh list cũ. Chương trình vẫn giữ `stock` để bảo toàn thứ tự nhập, đồng thời sử dụng `known` để kiểm tra trùng và `positions` để tra vị trí nhanh. Cách thiết kế này đáp ứng yêu cầu xử lý 200.000 mã trong thời gian ngắn và hạn chế việc nhập trùng đơn hàng.