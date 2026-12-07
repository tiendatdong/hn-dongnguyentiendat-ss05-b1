
from tich_diem import (
    tier,
    total_points,
    count_big,
    largest,
    add_bill,
    make_bills
)


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def show_menu():
    print("\n===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
        print("Điểm: 0 - Hạng: Thành viên")
        return

    for index, bill in enumerate(bills, start=1):
        print(f"{index}. {format_money(bill)}")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def handle_add_bill(bills):
    raw_amount = input("Số tiền hóa đơn (đồng): ")

    try:
        result = add_bill(bills, raw_amount)

        amount = int(raw_amount.strip())

        print(
            f"Đã thêm hóa đơn {format_money(amount)}. "
            f"Điểm mới: {result}."
        )

    except ValueError:
        print(
            "Lỗi: Số tiền phải là số nguyên từ "
            "1.000 đến 5.000.000"
        )


def handle_count_big(bills):
    raw_threshold = input("Ngưỡng (đồng): ")

    try:
        threshold = int(raw_threshold.strip())

        if str(threshold) != raw_threshold.strip() or threshold <= 0:
            raise ValueError

        result = count_big(bills, threshold)

        print(
            f"Có {result} hóa đơn từ "
            f"{format_money(threshold)} trở lên."
        )

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")


def show_largest(bills):
    result = largest(bills)

    if result is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {format_money(result)}")


def main():
    bills = make_bills()

    try:
        while True:
            show_menu()

            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                show_history(bills)

            elif choice == "2":
                handle_add_bill(bills)

            elif choice == "3":
                handle_count_big(bills)

            elif choice == "4":
                show_largest(bills)

            elif choice == "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

    except EOFError:
        return


if __name__ == "__main__":
    main()
