
def make_bills():
    return [45000, 120000, 59000, 35000, 210000, 65000]


def tier(points):
    if points >= 200:
        return "Kim cương"
    elif points >= 100:
        return "Vàng"
    elif points >= 50:
        return "Bạc"
    return "Thành viên"


def total_points(bills):
    if len(bills) == 0:
        return 0

    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    if len(bills) == 0:
        return 0

    count = 1 if bills[0] >= threshold else 0

    return count + count_big(bills[1:], threshold)


def largest(bills):
    if len(bills) == 0:
        return None

    if len(bills) == 1:
        return bills[0]

    rest_largest = largest(bills[1:])

    if bills[0] > rest_largest:
        return bills[0]

    return rest_largest


def add_bill(bills, amount):
    if isinstance(amount, bool):
        raise ValueError(
            "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
        )

    if isinstance(amount, int):
        value = amount
    elif isinstance(amount, str):
        raw_amount = amount.strip()

        if not raw_amount.isdigit():
            raise ValueError(
                "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
            )

        value = int(raw_amount)
    else:
        raise ValueError(
            "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
        )

    if value < 1000 or value > 5000000:
        raise ValueError(
            "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
        )

    bills.append(value)

    return total_points(bills)
