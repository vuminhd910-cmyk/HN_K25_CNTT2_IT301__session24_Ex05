# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không có | Danh sách đánh số từ 1 + `Có <n> phụ kiện` | Danh mục rỗng: `Có 0 phụ kiện` |
| 2. Ghép vừa đúng ngân sách | Chuỗi số tiền (1.000–50.000.000, có thể có dấu `.`) | `<ngân sách>: <cặp>, <s> bước` | Không có cặp / 1 món / rỗng: `<ngân sách>: không có hai món nào vừa đúng, <s> bước`; sai tiền: `Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000` |
| 3. Ghép sát ngân sách nhất | Chuỗi số tiền (1.000–50.000.000, có thể có dấu `.`) | `<ngân sách>: <cặp>, còn dư <dư>` | `<ngân sách>: không đủ mua hai món` (khi `< 2` món hoặc tổng nhỏ nhất vượt ngân sách) |
| 4. Thêm phụ kiện | Giá (chuỗi), mã (chuỗi), tên (chuỗi) | `Đã thêm <mã> ở vị trí <i>` (từ 1) | `Lỗi: ...` tương ứng cho giá, định dạng mã, trùng mã (kể cả khác chữ hoa/thường), độ dài tên; không sửa danh mục |
| 5. Thoát | Phím `5` | `Danh mục có <n> phụ kiện. Tạm biệt!` | Nhập sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `catalog = make_catalog()` và tập `codes` chứa các mã hiện có.
2. Vào vòng lặp `while True`: in menu, đọc `choice`.
3. Điều hướng `1`–`5`; với `2`, `3`, `4` bắt `ValueError` để in `Lỗi: <thông báo>` rồi `continue`, không làm sập chương trình.
4. Khi chọn `5`, in tổng kết và `break`.

## 3. Các bước, lưu đồ của exact_pair; chạy tay

- **B1**: Khởi tạo `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
- **B2**: Lặp khi `lo < hi`.
- **B3**: Tăng `steps += 1`, tính `total = catalog[lo][0] + catalog[hi][0]`.
- **B4**: Nếu `total == budget` trả về `((catalog[lo], catalog[hi]), steps)`.
- **B5**: Nếu `total < budget` thì `lo += 1`, ngược lại `hi -= 1`.
- **B6**: Kết thúc vòng lặp, trả về `(None, steps)`.

Lưu đồ: `[Bắt đầu] -> [lo < hi?] --Sai--> [Trả (None, steps)]`, `--Đúng--> [steps++, total = p[lo]+p[hi]] -> [total == budget?] --Đúng--> [Trả cặp, steps]`, `--Sai--> [total < budget?] --Đúng--> [lo++] --Đúng--> [B2]`, `--Sai--> [hi--] -> [B2]`.

### Chạy tay ngân sách 800.000đ (danh mục mẫu 8 món)

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 980.000 | > 800.000 | `hi` giảm còn 6 |
| 2 | 0 | 6 | 740.000 | < 800.000 | `lo` tăng lên 1 |
| 3 | 1 | 6 | 800.000 | == 800.000 | Dừng, trả `FS201 + FS202` (3 bước) |

### Chạy tay ngân sách 180.000đ (danh mục mẫu 8 món)

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 980.000 | > 180.000 | `hi` giảm còn 6 |
| 2 | 0 | 6 | 740.000 | > 180.000 | `hi` giảm còn 5 |
| 3 | 0 | 5 | 580.000 | > 180.000 | `hi` giảm còn 4 |
| 4 | 0 | 4 | 480.000 | > 180.000 | `hi` giảm còn 3 |
| 5 | 0 | 3 | 340.000 | > 180.000 | `hi` giảm còn 2 |
| 6 | 0 | 2 | 340.000 | > 180.000 | `hi` giảm còn 1 |
| 7 | 0 | 1 | 240.000 | > 180.000 | `hi` giảm còn 0 (`lo < hi` sai -> dừng, 7 bước) |

## 4. Vì sao bỏ được một món

Danh mục phải **đã xếp tăng dần theo giá**. Khi `lo < hi`:
- Nếu `p[lo] + p[hi] < budget`, mọi tổng `p[lo] + p[k]` với `lo < k <= hi` đều `<= p[lo] + p[hi] < budget`, nên `lo` không thể tạo cặp đạt `budget` với bất kỳ món nào bên phải; loại bỏ `lo` bằng `lo += 1`.
- Nếu `p[lo] + p[hi] > budget`, mọi tổng `p[k] + p[hi]` với `lo <= k < hi` đều `>= p[lo] + p[hi] > budget`, nên `hi` không thể tạo cặp đạt `budget` với bất kỳ món nào bên trái; loại bỏ `hi` bằng `hi -= 1`.

## 5. Thiết kế closest_pair; chạy tay 1.000.000đ

- **Khi nào ghi kỷ lục**: khi `total <= budget` và (`best_pair is None` hoặc `total > best_total`). Dùng `>` nghiêm ngặt để giữ cặp gặp trước nếu có đồng hạng.
- **Dịch con trỏ**: khi `total <= budget`, tăng `lo += 1` để thử tổng lớn hơn (vì `hi` đang là giới hạn trên hiện tại); khi `total > budget`, giảm `hi -= 1`.
- **Chạy tay 1.000.000đ**: `(0, 7)` có tổng `980.000 <= 1.000.000` -> ghi kỷ lục `(FS204, FS205)`, `lo = 1`. Các bước tiếp theo `(1, 7)=1.040.000` (`hi=6`), `(1, 6)=800.000` (`lo=2`), `(2, 6)=900.000` (`lo=3`), `(3, 6)=900.000` (`lo=4`), `(4, 6)=1.040.000` (`hi=5`), `(4, 5)=880.000` (`lo=5`). Dừng, trả `(FS204, FS205)` (dư `20.000đ`).

## 6. Big-O

| Thao tác | Hai con trỏ / chèn nhị phân | Bản cũ (thử mọi cặp / xếp lại) |
|---|---|---|
| `exact_pair` | $O(n)$ thời gian, tối đa $n - 1$ bước, $O(1)$ bộ nhớ phụ | $O(n^2)$ thời gian |
| `closest_pair` | $O(n)$ thời gian, tối đa $n - 1$ bước, $O(1)$ bộ nhớ phụ | $O(n^2)$ thời gian |
| `add_item` | Tìm vị trí $O(\log n)$, dịch chuyển mảng `insert` $O(n)$ | Xếp lại toàn bộ $O(n \log n)$ | 