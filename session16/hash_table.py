class HashTable:
    def __init__(self):
        self.student = {}
    # hàm thêm sinh viên
    def add_student(self, msv, ten, lop):
        key = msv
        value = {
            "name":ten,
            "class":lop
        }
        self.student[key] = value
    #  hàm hiển thị danh sách sinh viên
    def show_students (self):
        print("Danh sách sinh viên là:",self.student)
    # hàm lấy thông tin sinh viên theo mã sinh viên
    def get_student_by_id(self,msv):
        try:
            student_info = self.student[msv]
            print(f"thông tin sinh viên có mã {msv} là:", student_info)
        except KeyError:
            print(f"không tìm thấy sinh viên  có mã {msv}")
students = HashTable()
students.add_student("msv01","kim ngân","cntt4")
students.add_student("msv02","văn diệp","cntt4")
students.add_student("msv03","văn thái","cntt4")
# students.show_students()
students.get_student_by_id("msv011")