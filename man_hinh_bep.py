
def add_order(board, text):
    # Chuẩn hóa tên món.
    text = text.strip()

    if not 1 <= len(text) <= 40:
        raise ValueError("Tên món phải có từ 1 đến 40 ký tự")

    # Tạo mã đơn mới.
    board.issued += 1
    code = f"JB{board.issued:03d}"
    order = (code, text)

    # Lưu đơn cũ nhất nếu màn hình đã đầy.
    removed_order = None

    if len(board.orders) == SCREEN_SIZE:
        removed_order = board.orders[0]

    # deque tự loại đơn cũ nhất nếu đã đầy.
    board.orders.append(order)

    return order, removed_order


def finish(board, text):
    # Chuẩn hóa mã đơn: bỏ khoảng trắng và chuyển thành chữ hoa.
    code = text.strip().upper()

    # Tìm đơn cần hoàn thành.
    for order in board.orders:
        if order[0] == code:
            board.orders.remove(order)
            return order

    raise ValueError(f"Đơn {code} không có trên màn hình")


def keep_last_deque(n, m):
    # deque tự giữ tối đa n phần tử gần nhất.
    items = deque(maxlen=n)

    for k in range(m):
        items.append(k)

    return items


def bench_window(sizes, m=20000):
    results = []

    # Đo thời gian chạy từng cách với cùng n và m.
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
