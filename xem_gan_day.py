
from collections import deque


class RecentlyViewed:
    """Giữ tối đa limit sản phẩm đã xem gần nhất, mới nhất trước."""

    def __init__(self, limit):
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")

        # Đầu trái là mới nhất, đầu phải là cũ nhất.
        self._items = deque(maxlen=limit)

    def view(self, product):
        """Ghi nhận sản phẩm vừa xem."""
        # Chuẩn hóa mã sản phẩm.
        code = product.strip().upper()

        # Không lưu mã rỗng.
        if not code:
            return

        # Nếu đã tồn tại thì xóa vị trí cũ trước khi đưa lên đầu.
        # Việc tìm và xóa có độ phức tạp O(N).
        try:
            self._items.remove(code)
        except ValueError:
            pass

        # Thêm vào đầu deque.
        # Nếu đầy, deque tự loại sản phẩm cũ nhất ở bên phải.
        self._items.appendleft(code)


    def set_limit(self, limit):
        """Đổi giới hạn và giữ lại các sản phẩm mới nhất."""
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")

        # Lấy tối đa limit phần tử từ bên trái (mới nhất).
        # islice tránh phải chuyển toàn bộ deque thành list.
        from itertools import islice

        self._items = deque(
            islice(self._items, limit),
            maxlen=limit
        )


    def clear(self):
        """Xóa toàn bộ lịch sử xem."""
        self._items.clear()

    def items(self):
        return list(self._items)


if __name__ == "__main__":
    history = RecentlyViewed(3)

    for product in ("SP01", "sp02", " SP03 ", "SP04", "SP02", "   "):
        history.view(product)
        print(f"Xem {product!r:9} -> {history.items()}")

    history.set_limit(2)
    print("Giới hạn 2:", history.items())

    history.set_limit(5)
    history.view("SP09")
    print("Giới hạn 5, xem SP09:", history.items())
