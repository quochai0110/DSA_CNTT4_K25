class TableStudentHash:
    def __init__(self, capacity):
        self.capacity=capacity
        self.table = [None] * capacity
        
    def hash_by_name(self, name):
        total = 0
        
        for char in name:
            total = total * 67 + ord(char)
        index = total % self.capacity
        return index
    
    def add_student(self,msv, name, class_name):
        index = self.hash_by_name(name)
        student = {
            "name" : name,
            "class" : class_name,
            "msv":msv
        }
        self.table[index] = student
    def search_student_by_name(self, name):
        index = self.hash_by_name(name)
        student = self.table[index]
        
        if student is None:
            print("Không tìm thấy sv", name)
            return
        
        print("Thông tin sinh viên là:", student)
    def print_table(self):
            print("danh sách: ", self.table)
hash_by = TableStudentHash(20)
hash_by.add_student("sv001","lê thành đạt","cntt4")
hash_by.add_student("sv002","trần huy đạt","cntt3")
hash_by.add_student("sv003","kim ngân","cntt1")
hash_by.add_student("sv005","kim ngân","cntt4")
hash_by.print_table()
# hash_by.search_student_by_name("vũ quang việt")
