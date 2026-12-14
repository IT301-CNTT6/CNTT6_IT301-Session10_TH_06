
import timeit
from collections import deque


SCREEN_SIZE = 6
SIZES = (1000, 2000, 4000)


class Board:
    def __init__(self):
        self.orders = deque(maxlen=SCREEN_SIZE)
        self.issued = 0


def make_board():
    board = Board()

    items = [
        "Gà giòn 2 miếng",
        "Mì Ý sốt bò",
        "Burger tôm",
        "Gà giòn 1 miếng",
        "Kem sundae"
    ]

    for item in items:
        board.issued += 1
        code = f"JB{board.issued:03d}"
        board.orders.append((code, item))

    return board


def keep_last_del(n, m):
    items = []

    for k in range(m):
        items.append(k)

        if len(items) > n:
            del items[0]

    return items


def keep_last_slice(n, m):
    items = []

    for k in range(m):
        items.append(k)

        if len(items) > n:
            items = items[-n:]

    return items


def add_order(board, text):
    text = text.strip()

    if not 1 <= len(text) <= 40:
        raise ValueError("Tên món phải có từ 1 đến 40 ký tự")

    board.issued += 1
    code = f"JB{board.issued:03d}"
    order = (code, text)

    removed_order = None

    if len(board.orders) == SCREEN_SIZE:
        removed_order = board.orders[0]

    board.orders.append(order)

    return order, removed_order


def finish(board, text):
    code = text.strip().upper()

    for order in board.orders:
        if order[0] == code:
            board.orders.remove(order)
            return order

    raise ValueError(f"Đơn {code} không có trên màn hình")


def keep_last_deque(n, m):
    items = deque(maxlen=n)

    for k in range(m):
        items.append(k)

    return items


def bench_window(sizes, m=20000):
    results = []

    for n in sizes:
        del_time = timeit.timeit(
            lambda: keep_last_del(n, m),
            number=1
        ) * 1000

        slice_time = timeit.timeit(
            lambda: keep_last_slice(n, m),
            number=1
        ) * 1000

        deque_time = timeit.timeit(
            lambda: keep_last_deque(n, m),
            number=1
        ) * 1000

        results.append((n, del_time, slice_time, deque_time))

    return results


def show_menu():
    print("\n===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình bếp")
    print("2. Thêm đơn mới")
    print("3. Bếp làm xong đơn")
    print("4. Đo hiệu năng")
    print("5. Thoát chương trình")
