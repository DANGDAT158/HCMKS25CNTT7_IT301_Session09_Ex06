"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                current = line.head
                while current is not None:
                    code, account, amount = current.value
                    print(f"{code} | {account} | {money(amount)}")
                    current = current.next
                print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")
            elif choice == "2":
                account = input("Tài khoản nhận: ")
                amount = input("Số tiền: ")
                code, _, value = submit(line, account, amount)
                print(f"Đã nhập {code}: {money(value)}. Còn {line.size} lệnh chờ.")
            elif choice == "3":
                for code, _, amount in process(line, input("Số lệnh cần xử lý: ")):
                    print(f"Đã xử lý {code}: {money(amount)}")
                print(f"Còn {line.size} lệnh chờ.")
            elif choice == "4":
                print("n | pop(0) (ms) | remove_first (ms)")
                for n, list_ms, node_ms in bench_drain(SIZES):
                    print(f"{n} | {list_ms:.1f} | {node_ms:.1f}")
                slot, node = memory_per_item()
                print(f"Bộ nhớ mỗi phần tử: list {slot:g} byte, node {node} byte")
            elif choice == "5":
                print("Agribank cảm ơn quý khách!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
