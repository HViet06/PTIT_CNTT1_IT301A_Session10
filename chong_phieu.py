
"""Chồng phiếu xuất kho Tiki, cài ngăn xếp bằng chuỗi nút."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class SlipStack:
    # Phiếu in sau cùng nằm trên cùng (head).
    # Rỗng: pop() và peek() báo IndexError("ngăn xếp rỗng").
    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, slip):
        """Thêm phiếu vào đầu ngăn xếp."""
        self.head = Node(slip, self.head)
        self._size += 1

    def pop(self):
        """Lấy phiếu trên cùng và xóa node đầu."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        # Lưu giá trị trước khi thay đổi head.
        value = self.head.value

        # Chuyển head sang node kế tiếp.
        self.head = self.head.next

        # Cập nhật số lượng phiếu.
        self._size -= 1

        return value

    def peek(self):
        """Xem phiếu trên cùng mà không xóa."""
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        """Kiểm tra ngăn xếp có rỗng không."""
        return self.head is None

    def size(self):
        """Trả về số phiếu hiện tại."""
        return self._size


if __name__ == "__main__":
    slips = SlipStack()

    for code in ("PX01", "PX02", "PX03"):
        slips.push(code)

    print(
        "Xử lý:", slips.pop(), slips.pop(),
        "| còn", slips.size(), "phiếu, trên cùng:", slips.peek()
    )

    print(
        "Xử lý:", slips.pop(),
        "| rỗng:", slips.is_empty(),
        "| còn", slips.size(), "phiếu"
    )

    try:
        print("Xem chồng rỗng:", slips.peek())
    except IndexError as error:
        print("Xem chồng rỗng:", error)
