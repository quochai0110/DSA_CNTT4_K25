""" 
SINGLY LINKED LIST :
+ sinh ra để quyết vấn đề muốn thêm phần tử vào đầu và tốc độ xử lý nhanh
+ khi cấp phát ô nhớ không cần liền kề như MẢNG
tuy nhiên DSLK thì nó tốn ô nhớ hơn MẢNG THÌ PHẢI LƯU THÊM CON TRỎ NEXT
DSLK = BAO GỒM CÁC NODE (VALUE, CON TRỎ NEXT)
CÁC BƯỚC KHỞI TẠO DANH SÁCH LIÊN KẾT ĐƠN
B1: ĐI TẠO CÁC NODE
B2: ĐI LIÊN KẾT CÁC NODE LẠI VỚI NHAU

"""
class Node:
    def __init__(self, value):
        self.value = value
        self.next  = None
node_1 = Node(10)
node_2 = Node(20)
node_3 = Node(30)
# print("node là : ", node_1.__dict__)
node_1.next = node_2
node_2.next = node_3
#  tạo danh sách liên kết
class SinglyLinkedList:
    def __init__(self):
        self.head = node_1
        self.tail = None
# DANH SÁCH LIÊN KẾT ĐƠN
linked_list = SinglyLinkedList()

# HÀM HIỂN THỊ CÁC NODE TRONG DANH SÁCH
def print_node (param):
    count = 1
    current = param.head
    while current is not None:
        print(f"giá trị node {count} là : ", current.value )
        current = current.next
        count += 1
    
#  THÊM PHẦN TỬ VÀO ĐẦU DANH SÁCH LIÊN KẾT
""" 
    B1: tạo node
    B2: tạo liên kết
        2.1 : new_node.next trỏ đến phần tử đầu tiên
        2.2 : self.head trỏ đến new_node
"""
def insert_head(list, value):
    new_node = Node(value)
    # Kiểm tra xem danh sách đã có node nào hay chưa? nếu chưa có lấy nó làm đầu
    #  có rồi thì thêm bình thường
    if list.head is None:
        list.head = new_node
        list.tail = new_node
        return
    new_node.next = list.head
    list.head = new_node
    
insert_head(linked_list,5)


# THÊM VÀO CUỐI
""" 
    B1: tạo Node
    B2: duyệt từ head đến tail
    B3: cập nhật liên kết
"""
def insert_tail(self, value):
    new_node = Node(value)
    current = self.head
    while current.next is not None:
        current = current.next
    current.next = new_node
    self.tail    = new_node
insert_tail(linked_list,40)
print_node(linked_list)
#  THÊM VÀO VỊ TRÍ BẤT KÌ?
