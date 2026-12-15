""" 
DANH SÁCH LIÊN KẾT ĐÔI:
+ CÓ THỂ DUYỆT ĐƯỢC 2 CHIỀU
+ TỐN Ô NHỚ HƠN SO VỚI VIỆC DÙNG LIÊN KẾT ĐƠN VÌ NÓ PHẢI LƯU THÊM 1 CON TRỎ PRE
+ MỖI NODE GỒM 3 THÀNH PHẦN
    1. GIÁ TRỊ
    2. CON TRỎ NEXT
    3. CON TRỎ PRE
"""
# KHỞI TẠO NODE
class Node:
    def __init__(self, value):
        self.value = value
        self. next = None
        self. pre = None
node_1 = Node(10)
node_2 = Node(20)
node_3 = Node(30)
print("node đầu tiên", node_1.__dict__)
# TẠO DANH SÁCH
class DoublyLinkedList:
    def __init__(self):
        self.head = None 
        self.tail = None
db_ll = DoublyLinkedList()

# TẠO HÀM THÊM NODE VÀO ĐẦU
def insert_head(self, value):
    new_node = Node(value)
    # kiểm tra trong danh sách có nốt nào hay chưa
    if self.head is None:
        self.head = new_node
        self.tail = new_node
        return
    new_node.next = self.head
    self.head.pre = new_node
    self.head = new_node
insert_head(db_ll,30)
insert_head(db_ll, 20)
insert_head(db_ll, 10)
# TẠO HÀM HIỂN THỊ DANH SÁCH NODE
def print_node(self):
    current = self.head
    while current is not None:
        print("giá trị node", current.value)
        current = current.next
print_node(db_ll)