"""Câu 2 & Câu 6: Hàng đợi hỗ trợ kỹ thuật cài bằng danh sách liên kết đơn."""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self._size == 0
# Kiểm tra phần tử đầu tiên của hàng đợi
    def peek(self):
        """Có sẵn."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn."""
        kq = []
        cur = self.head
        while cur is not None:
            kq.append(cur.value)
            cur = cur.next
        return kq

    def enqueue(self, value):
        # HOAN_THIEN (Câu 2a)
        """ 
        CÁC BƯỚC LÀM:
        B1: KIỂM TRA HÀNG ĐỢI CÓ PHẦN TỬ HAY KHÔNG
            1.1 : Nếu không có thì head và tail trỏ đến new_node
            1.2 : Nếu có phần tử rồi: cập nhật lại liên kết tail
        B2: TĂNG SIZE
        """
        new_node = Node(value)
        if self.is_empty() == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail      = new_node
        self._size += 1

    def dequeue(self):
        # HOAN_THIEN (Câu 2b)
        """ 
        CÁC BƯỚC LÀM 
        B1: KIỂM TRA HÀNG ĐỢI CÓ PHẦN TỬ HAY KHÔNG
            B1.1: NẾU KHÔNG CÓ THÌ KHÔNG XÓA
            B1.2: NẾU CÓ CẬP NHẬT HEAD RỒI GIẢM SIZE
        """
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        # HOAN_THIEN (Câu 2c)
        return self._size

    def huy_yeu_cau(self, ma):
        # PHA_2 (Câu 6)
        pass

