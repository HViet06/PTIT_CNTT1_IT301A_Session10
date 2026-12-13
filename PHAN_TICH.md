# Phân tích lỗi: chồng phiếu xuất kho cài bằng chuỗi nút

## 1. Chuỗi nút sau ba lần push; head sau lần pop đầu

Thứ tự push: PX01 → PX02 → PX03.

Vì `push()` thêm node vào đầu nên chuỗi liên kết là:

```text
head
 |
 v
[PX03] -> [PX02] -> [PX01] -> None
```

Sau lần `pop()` đầu tiên của code cũ, `head` vẫn trỏ đến node PX03.

Nguyên nhân: hàm chỉ đọc `self.head.value` rồi trả về, không chuyển `head` sang node tiếp theo. Vì vậy, những lần `pop()` tiếp theo vẫn lấy PX03.

## 2. Sửa pop; thứ tự các dòng

Cần thực hiện theo thứ tự:

1. Kiểm tra chồng rỗng.
2. Lưu giá trị ở node đầu.
3. Chuyển `head` sang node tiếp theo.
4. Giảm `_size`.
5. Trả về giá trị đã lưu.

Code sửa:

```python
value = self.head.value
self.head = self.head.next
self._size -= 1
return value
```

Phải đọc giá trị trước khi chuyển `head`. Nếu chuyển `head` trước rồi mới đọc `self.head.value`, chương trình sẽ lấy giá trị của node kế tiếp thay vì node cần xử lý. Nếu chồng chỉ có một node, `head` sẽ thành `None` và việc truy cập `.value` gây lỗi.

## 3. Nút PX03 cũ sau khi sửa

Sau khi chuyển `head` sang PX02, node PX03 không còn được chồng tham chiếu nữa.

Nếu không còn biến hoặc đối tượng nào khác tham chiếu đến node PX03, Python sẽ tự động thu hồi bộ nhớ của node khi cơ chế quản lý bộ nhớ cho phép. Đây là cơ chế quản lý bộ nhớ tự động của Python.

## 4. peek trả None

Theo đặc tả, khi chồng rỗng, `peek()` phải báo `IndexError("ngăn xếp rỗng")`.

Trả về `None` là sai vì `None` có thể bị hiểu nhầm là một giá trị hợp lệ. Ví dụ, màn hình quầy nhận `None` và hiển thị như mã phiếu, khiến nhân viên tưởng rằng có một phiếu không có mã thay vì chồng đã rỗng.

## 5. Big-O; vì sao cần _size

| Phương thức | Độ phức tạp | Giải thích |
|---|---|---|
| push | O(1) | Tạo node và nối vào đầu |
| pop | O(1) | Lấy node đầu và chuyển head |
| peek | O(1) | Đọc giá trị ở head |
| size | O(1) | Trả về `_size` |

Cần `_size` để lấy số phiếu còn lại trong O(1). Nếu không lưu biến này, chương trình phải duyệt toàn bộ chuỗi node để đếm, mất O(n).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Chồng có một phiếu A, gọi pop | Trả về A, chồng rỗng, size = 0 | Đạt |
| Gọi pop trên chồng rỗng | IndexError: `ngăn xếp rỗng` | Đạt |
| Push A, pop hết, sau đó push B | B trở thành phiếu trên cùng, size = 1 | Đạt |
| Push A, B rồi gọi peek hai lần | Cả hai lần đều trả về B, size không đổi | Đạt |

## 7. So sánh SlipStack và ArrayStack

| Tiêu chí | SlipStack (chuỗi nút) | ArrayStack (list) |
|---|---|---|
| push | O(1) | O(1) trung bình |
| pop | O(1) | O(1) trung bình |
| peek | O(1) | O(1) |
| size | O(1) nhờ `_size` | O(1) nhờ `len()` |
| Bộ nhớ thêm | Mỗi node có tham chiếu `next` và phần quản lý đối tượng | Lưu tham chiếu đến phần tử trong mảng động |
| Đặc điểm | Không cần cấp phát mảng liên tục; mỗi node có chi phí bộ nhớ riêng | Thường tiết kiệm bộ nhớ hơn trên mỗi phần tử nhưng có thể cần vùng dung lượng dự phòng |

Kết luận: Cả hai cách đều phù hợp với thao tác ngăn xếp LIFO. ArrayStack thường tiết kiệm bộ nhớ hơn; SlipStack phù hợp khi muốn cài đặt bằng chuỗi node và không cần mảng động.