# Phân tích và thiết kế: sản phẩm đã xem gần đây

## 1. Input / Output

| Phương thức | Đầu vào | Trả về / tác dụng | Trong các bẫy |
|---|---|---|---|
| `RecentlyViewed(limit)` | Số nguyên dương | Tạo lịch sử xem với giới hạn limit | 0, số âm, số thực, chuỗi đều báo `ValueError("Giới hạn phải là số nguyên dương")` |
| `view(product)` | Mã sản phẩm dạng chuỗi | Chuẩn hóa mã, đưa sản phẩm lên đầu, giới hạn số lượng | Xem lại thì không tạo mã trùng; mã rỗng bị bỏ qua; giới hạn 1 chỉ giữ sản phẩm vừa xem |
| `items()` | Không có | Trả về list mã sản phẩm, mới nhất trước | Danh sách rỗng trả về `[]` |
| `set_limit(limit)` | Số nguyên dương | Thay đổi giới hạn, giữ sản phẩm mới nhất | Giảm giới hạn thì bỏ sản phẩm cũ; tăng giới hạn không làm mất dữ liệu |
| `clear()` | Không có | Xóa toàn bộ lịch sử | Sau khi xóa, xem sản phẩm mới thì danh sách bắt đầu lại |

## 2. Đầu nào là mới nhất; maxlen bỏ phía nào

Chọn đầu trái của deque làm vị trí sản phẩm mới nhất.

```text
Mới nhất                         Cũ nhất
   |                                |
   v                                v
[SP04] <-> [SP03] <-> [SP02]
 left                          right
```

Khi thêm sản phẩm mới, dùng `appendleft()`.

Deque có `maxlen=N`. Khi đầy và gọi `appendleft()`, deque tự loại phần tử ở đầu phải. Đây chính là sản phẩm cũ nhất nên phù hợp với yêu cầu.

Nếu thêm nhầm bằng `append()` thì deque sẽ loại phần tử ở đầu trái, tức sản phẩm mới nhất. Vì vậy phải thống nhất hướng thêm dữ liệu.

## 3. Các bước của view; chạy tay

Các bước:

1. Bỏ khoảng trắng hai đầu và chuyển mã thành chữ in hoa.
2. Nếu mã rỗng thì bỏ qua.
3. Nếu sản phẩm đã tồn tại, xóa vị trí cũ bằng `remove()`.
4. Thêm sản phẩm vào đầu deque bằng `appendleft()`.
5. Nếu vượt giới hạn, deque tự loại sản phẩm cũ nhất ở bên phải.

Chạy tay với giới hạn 3:

| Lượt xem | Danh sách sau lượt |
|---|---|
| SP01 | [SP01] |
| sp02 | [SP02, SP01] |
| SP03 | [SP03, SP02, SP01] |
| SP04 | [SP04, SP03, SP02] |
| SP02 | [SP02, SP04, SP03] |

Khi xem lại SP02, xóa SP02 ở vị trí cũ rồi đưa lên đầu. Danh sách không có mã trùng.

## 4. set_limit

Thuộc tính `maxlen` của deque không thể thay đổi sau khi tạo.

Vì vậy, khi đổi giới hạn:

1. Kiểm tra giới hạn mới là số nguyên dương.
2. Tạo deque mới với `maxlen` mới, lấy dữ liệu từ deque cũ.
3. Gán deque mới vào thuộc tính `_items`.

Deque giữ thứ tự từ trái sang phải. Nếu giảm giới hạn, các phần tử cũ nhất ở bên phải tự bị loại. Nếu tăng giới hạn, dữ liệu hiện tại được giữ nguyên.

Ví dụ:

```text
Trước:       [D, C, B, A]   giới hạn 4
Giảm còn 2:  [D, C]
Tăng lên 3:  [D, C]
Xem E:       [E, D, C]
```

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Giới hạn 3, xem A, B, C, D | [D, C, B] | Điền sau khi chạy |
| Giới hạn 3, xem A, B, C, A | [A, C, B] | Điền sau khi chạy |
| Xem `sp01`, ` SP01 `, `   `, `""` | [SP01] | Điền sau khi chạy |
| Giới hạn 1, xem A rồi B | [B] | Điền sau khi chạy |
| Giới hạn 4, xem A, B, C, D rồi giảm còn 2 | [D, C] | Điền sau khi chạy |
| Tăng giới hạn lên 3 rồi xem E, F | [F, E, D] | Điền sau khi chạy |
| Tạo hoặc đổi giới hạn bằng 0, -1, 2.5, "3" | Báo `Giới hạn phải là số nguyên dương`; dữ liệu cũ không đổi | Điền sau khi chạy |
| Xóa lịch sử rồi xem B | [B] | Điền sau khi chạy |

## 6. Độ phức tạp

Gọi N là giới hạn số sản phẩm được lưu.

| Phương thức | Độ phức tạp | Giải thích |
|---|---|---|
| `view` | O(N) | Kiểm tra sản phẩm đã tồn tại và xóa sản phẩm cũ cần duyệt deque |
| `items` | O(N) | Sao chép các phần tử deque thành list |
| `set_limit` | O(N) | Tạo deque mới và sao chép dữ liệu hiện có |
| `clear` | O(N) | Xóa các phần tử đang lưu |

Việc kiểm tra sản phẩm đã có cần tối đa N phép so sánh trong trường hợp không tìm thấy hoặc sản phẩm ở cuối deque. Nếu tìm thấy sớm thì số phép so sánh ít hơn.

Test 200.000 lượt xem sử dụng giới hạn 20 vì mỗi lượt chỉ phải kiểm tra tối đa 20 sản phẩm. Tổng số phép so sánh tối đa khoảng 4 triệu, vẫn phù hợp với yêu cầu thời gian.

So với list, `insert(0, product)` phải dịch chuyển các phần tử hiện có nên tốn O(N) cho mỗi lần thêm. Deque thêm hoặc xóa ở hai đầu trong O(1). Tuy nhiên, việc tìm và xóa sản phẩm đã tồn tại vẫn là O(N).

Kết luận: deque phù hợp với lịch sử xem gần đây vì thao tác thêm mới và loại sản phẩm cũ ở hai đầu rất hiệu quả. Với giới hạn nhỏ như 20 sản phẩm, chi phí tìm kiếm tuyến tính là chấp nhận được.