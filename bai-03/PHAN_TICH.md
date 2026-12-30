
# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem số chuyến từng giờ | Không có | In số chuyến từng giờ từ 0 đến 23 và số giờ | Không có |
| Khung giờ đông nhất | k (chuỗi, chuyển thành int) | Đông nhất: khung giờ, tổng số chuyến | Lỗi: Số giờ phải là số nguyên từ 1 đến 24 |
| Khung giờ vắng nhất | k (chuỗi, chuyển thành int) | Vắng nhất: khung giờ, tổng số chuyến | Lỗi: Số giờ phải là số nguyên từ 1 đến 24 |
| Trung bình trượt | k (chuỗi, chuyển thành int) | In k, số khung và các giá trị trung bình có 1 chữ số thập phân | Lỗi: Số giờ phải là số nguyên từ 1 đến 24 |
| Thoát | Lựa chọn 5 | Tạm biệt! | Lựa chọn không hợp lệ nếu không phải 1 đến 5 |

### Các trường hợp đặc biệt

- k = 1: có 24 khung, mỗi khung gồm một giờ.
- k = 24: có một khung từ 0h đến 23h.
- k = 0, k = 25 hoặc nhập chữ: chương trình in thông báo lỗi.
- Hàm nghiệp vụ nhận k không hợp lệ: trả về list rỗng hoặc None.
- Các hàm không làm thay đổi danh sách dữ liệu gốc.

## 2. Luồng chương trình

1. Gọi make_trips() để lấy danh sách số chuyến.
2. Tính số giờ bằng len(trips).
3. Hiển thị menu và nhận lựa chọn.
4. Nếu chọn 1, duyệt danh sách và in số chuyến từng giờ.
5. Nếu chọn 2, nhập k, kiểm tra bằng check_window(), gọi busiest() và in kết quả.
6. Nếu chọn 3, nhập k, kiểm tra bằng check_window(), gọi quietest() và in kết quả.
7. Nếu chọn 4, nhập k, kiểm tra bằng check_window(), gọi moving_average() và in kết quả.
8. Nếu dữ liệu k không hợp lệ, bắt ValueError và in thông báo lỗi.
9. Nếu chọn 5, in Tạm biệt! và kết thúc.
10. Nếu lựa chọn không hợp lệ, in thông báo lỗi và tiếp tục menu.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

### 3.1. Các bước thực hiện

- B1: Nhận danh sách trips và số giờ k.
- B2: Kiểm tra k có phải số nguyên hợp lệ và nằm trong khoảng từ 1 đến n hay không.
- B3: Nếu k không hợp lệ, trả về danh sách rỗng.
- B4: Tính tổng k phần tử đầu tiên.
- B5: Lưu tổng cửa sổ đầu tiên vào danh sách kết quả.
- B6: Duyệt các phần tử còn lại. Mỗi bước thêm số chuyến giờ mới và trừ số chuyến giờ cũ.
- B7: Lưu tổng mới vào danh sách kết quả.
- B8: Trả về danh sách tổng các khung.

### 3.2. Chạy tay với k = 3

Dữ liệu đầu: [40, 25, 15, 10, 20, 60, 180, 420, 510, ...]

Tổng ban đầu:

40 + 25 + 15 = 80

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---:|
| 0h-2h | Khởi tạo 0h, 1h, 2h | Không có | 80 |
| 1h-3h | 3h: 10 | 0h: 40 | 50 |
| 2h-4h | 4h: 20 | 1h: 25 | 45 |
| 3h-5h | 5h: 60 | 2h: 15 | 90 |
| 4h-6h | 6h: 180 | 3h: 10 | 260 |

Ví dụ tính khung 4h-6h:

90 + 180 - 10 = 260

### 3.3. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Nhận trips và k]
    B --> C{1 <= k <= n và k hợp lệ?}
    C -- Không --> D[Trả về danh sách rỗng]
    C -- Có --> E[Tính tổng k phần tử đầu]
    E --> F[Lưu tổng đầu tiên]
    F --> G{Còn giờ mới?}
    G -- Có --> H[Thêm số chuyến giờ mới]
    H --> I[Trừ số chuyến giờ cũ]
    I --> J[Lưu tổng mới]
    J --> G
    G -- Không --> K[Trả về danh sách tổng]
    D --> L([Kết thúc])
    K --> L
```

## 4. Số khung; dấu so sánh trong busiest

Gọi:
- n là số phần tử trong danh sách.
- k là số giờ của mỗi khung.

Số khung hợp lệ:

n - k + 1

Ví dụ với n = 24:

- k = 1: 24 khung.
- k = 3: 22 khung.
- k = 24: 1 khung.
- k > 24: không có khung hợp lệ.

Khi k lớn hơn n, không đủ phần tử để tạo một khung liên tiếp có k giờ nên không có khung nào.

Trong hàm busiest(), dùng dấu >:

```python
if sums[i] > max_sum:
    max_sum = sums[i]
    start = i
```

Dấu > giúp giữ lại khung xuất hiện sớm nhất khi hai khung có tổng bằng nhau.

Ví dụ k = 1:
- Giờ 8 có 510 chuyến.
- Giờ 18 có 510 chuyến.

Kết quả phải chọn 8h-8h vì giờ 8 xuất hiện trước giờ 18.

Nếu dùng >=, chương trình sẽ cập nhật sang khung xuất hiện sau và trả về giờ 18.

Trong quietest(), dùng dấu < để giữ khung có tổng nhỏ nhất xuất hiện sớm nhất.

## 5. Số phép cộng và Big-O

### 5.1. Bản cũ: cộng lại từng khung

Mỗi khung cần k - 1 phép cộng.

Số khung là n - k + 1.

Tổng số phép cộng:

(n - k + 1) * (k - 1)

Với n = 300.000 và k = 100.000:

(300.000 - 100.000 + 1) * (100.000 - 1)

= 200.001 * 99.999

= 19.999.899.999 phép cộng.

Độ phức tạp thời gian: O(n * k).

### 5.2. Bản mới: cửa sổ trượt

- Khởi tạo tổng đầu tiên: k - 1 phép cộng.
- Dịch cửa sổ: n - k lần.
- Mỗi lần dịch có một phép cộng để thêm giờ mới và một phép trừ để bỏ giờ cũ.

Số phép cộng:

(k - 1) + (n - k) = n - 1

Với n = 300.000 và k = 100.000:

- Phép cộng: 299.999.
- Phép trừ: 200.000.
- Tổng phép cộng và trừ: 499.999.

Độ phức tạp thời gian: O(n).

### 5.3. Bảng so sánh

| Tiêu chí | Bản cũ | Bản mới |
|---|---|---|
| Cách tính | Cộng lại từng khung | Cửa sổ trượt |
| Số phép cộng | 19.999.899.999 | 299.999 |
| Số phép trừ | 0 | 200.000 |
| Độ phức tạp thời gian | O(n * k) | O(n) |
| Bộ nhớ kết quả | O(n) | O(n) |

Cửa sổ trượt nhanh hơn vì mỗi bước chỉ cần thêm một giờ mới và bỏ một giờ cũ, không phải tính lại toàn bộ k phần tử.
