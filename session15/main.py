class TableHash:
    def __init__(self, capacity):
        self.capacity = capacity
        self.table = [None] * capacity
    # HÀM BĂM
    def hash_func(self,msv):
        total = 0
        for char in msv:
            total = total*31 + ord(char)
        index = total % self.capacity
        return index
    # hàm thêm sinh viên
    def insert_std(self,msv,ten,lop):
        index = self.hash_func(msv)
        student = {
            "msv":msv,
            "name":ten,
            "class":lop
        }
        self.table[index] = student
    def print_table(self):
        print("danh sách: ", self.table)
    # hàm lấy thông tin sinh viên
    def get_student(self,msv):
        index = self.hash_func(msv)
        student = self.table[index]
        if student is None:
            print("không có sinh viên với mã",msv)
            return
        print(f"thông tin sinh viên có mã là {msv}là: ",student)
        
arr = [None, None, None]
arr[1] = "Data"
table_hash = TableHash(20)
table_hash.insert_std("sv001","lê thành đạt","cntt4")
table_hash.insert_std("sv002","trần huy đạt","cntt3")
table_hash.insert_std("sv003","kim ngân","cntt1")
# table_hash.print_table()
table_hash.get_student("sv003")

        