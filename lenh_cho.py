"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền). Lệnh được xử lý theo thứ tự nhập: lấy ở head, nhập ở tail.
Danh sách lệnh là danh sách liên kết đơn có head, tail, size. Không dùng list Python để lưu danh sách lệnh.
"""
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size; rỗng báo IndexError("danh sách rỗng, không có phần tử để lấy")."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None
        return value


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Nhập lệnh: tài khoản đủ 13 chữ số, số tiền là số nguyên 10.000 đến 500.000.000. Mã lệnh "LC" + số lệnh đã cấp (4 chữ số).
    Lỗi: "Số tài khoản phải gồm 13 chữ số", "Số tiền phải là số nguyên từ 10.000 đến 500.000.000". Trả về lệnh vừa nhập."""
    account = account_text.strip()
    if len(account) != 13 or not account.isascii() or not account.isdigit():
        raise ValueError("Số tài khoản phải gồm 13 chữ số")
    try:
        amount = int(amount_text.strip())
        if not 10000 <= amount <= 500000000:
            raise ValueError
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000") from None
    # Chỉ cấp mã khi dữ liệu hợp lệ.
    line.issued += 1
    order = (f"LC{line.issued:04d}", account, amount)
    line.add_last(order)
    return order


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""
    total = 0
    current = line.head
    while current is not None:
        total += current.value[2]
        current = current.next
    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh (k nguyên dương) theo thứ tự, trả về list lệnh đã xử lý.
    Lỗi: "Số lệnh phải là số nguyên dương"; không còn lệnh: "Không có lệnh chờ xử lý"."""
    try:
        k = int(k_text.strip())
        if k <= 0:
            raise ValueError
    except ValueError:
        raise ValueError("Số lệnh phải là số nguyên dương") from None
    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")
    return [line.remove_first() for _ in range(min(k, line.size))]


def bench_drain(sizes, number=1):
    """Với từng n: dựng sẵn list và OrderLine n phần tử (không tính giờ), đo (ms) lấy hết từ đầu bằng pop(0) và bằng remove_first.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    rows = []
    for n in sizes:
        list_time = node_time = 0.0
        for _ in range(number):
            # Dựng dữ liệu trước khi bắt đầu đo.
            values = list(range(n))
            line = OrderLine()
            for value in range(n):
                line.add_last(value)
            start = timeit.default_timer()
            while values:
                values.pop(0)
            list_time += timeit.default_timer() - start
            start = timeit.default_timer()
            while line.size:
                line.remove_first()
            node_time += timeit.default_timer() - start
        rows.append((n, list_time * 1000 / number, node_time * 1000 / number))
    return rows


def memory_per_item():
    """Byte cho mỗi phần tử: list = (getsizeof([0] * 1000) - getsizeof([])) / 1000; node = getsizeof(Node(0)) + getsizeof(Node(0).__dict__).
    Không tính bộ nhớ của chính giá trị. Trả về (byte mỗi ô list, byte mỗi node)."""
    slot = (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000
    sample = Node(0)
    return slot, sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)
