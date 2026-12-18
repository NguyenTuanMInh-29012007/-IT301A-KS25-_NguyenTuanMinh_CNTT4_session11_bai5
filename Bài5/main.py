"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn: ").strip()

        if choice == "1":
            for code, phone, amount in queue.requests:
                print(f"{code} | {phone} | {money(amount)}")
            print(f"Đang chờ: {len(queue.requests)} yêu cầu")

        elif choice == "2":
            phone_text = input("Số điện thoại: ")
            amount_text = input("Số tiền: ")
            try:
                code, _, amount = submit(queue, phone_text, amount_text)
                print(f"Đã nhận {code}: {money(amount)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            k_text = input("Số yêu cầu cần xử lý: ")
            try:
                for code, _, amount in process(queue, k_text):
                    print(f"Đã xử lý {code}: {money(amount)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | list.pop(0) ms | LinkedQueue ms | deque ms")
            for n, ms_list, ms_linked, ms_deque in bench_drain(SIZES):
                print(f"{n} | {ms_list:.2f} | {ms_linked:.2f} | {ms_deque:.2f}")
            n = SIZES[-1]
            mem_list, mem_deque = memory_report(n)
            print(f"Bộ nhớ với {n} phần tử: list {mem_list} byte, deque {mem_deque} byte")

        elif choice == "5":
            print("MoMo cảm ơn bạn!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
