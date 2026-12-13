
def main():
    board = make_board()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        try:
            # Chức năng 1: Xem màn hình bếp.
            if choice == "1":
                for code, item in board.orders:
                    print(f"{code} | {item}")

                print(f"Đang hiện {len(board.orders)}/{SCREEN_SIZE} đơn")

            # Chức năng 2: Thêm đơn mới.
            elif choice == "2":
                item = input("Món: ")

                order, removed_order = add_order(board, item)

                print(f"Đã thêm {order[0]}: {order[1]}.")

                if removed_order is not None:
                    print(f"{removed_order[0]} rời màn hình.")

            # Chức năng 3: Bếp làm xong đơn.
            elif choice == "3":
                code = input("Mã đơn: ")

                order = finish(board, code)

                print(f"Đã hoàn thành {order[0]}: {order[1]}.")

            # Chức năng 4: Đo ba cách giữ N phần tử gần nhất.
            elif choice == "4":
                results = bench_window(SIZES)

                print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")

                for n, del_time, slice_time, deque_time in results:
                    print(
                        f"{n} | {del_time:.1f} | "
                        f"{slice_time:.1f} | {deque_time:.1f}"
                    )

            # Chức năng 5: Thoát chương trình.
            elif choice == "5":
                print("Đã thoát chương trình.")
                break

            # Lựa chọn menu không hợp lệ.
            else:
                print("Lỗi: Vui lòng chọn từ 1 đến 5.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
