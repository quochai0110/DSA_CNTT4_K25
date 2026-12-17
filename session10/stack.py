""" 
NGĂN XẾP : VÀO TRƯỚC RA SAU : LAST IN FIRST OUT

"""
class Stack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.size = 0
    # Thêm phần tử vào ngăn xếp 
    def push (seft,value):
        # kiểm tra xem ngăn xếp còn trống hay không
        if  seft.size == seft.capacity:
            print("ngăn xếp đã đầy")
            return
        seft.data.append(value)
        seft.size += 1
    # lấy phần tử trong ngăn xếp ra 
    def pop_stack(self):
        # kiểm tra ngăn xếp có phần tử
        if self.size == 0:
            print("ngăn xếp rỗng!")
            return
        value= self.data.pop()
        print("phần tử đỉnh được lấy ra: ", value)
        self.size -= 1
    # kiểm tra xem phần tử đỉnh là ông nào?
    
    def peek (self):
         # kiểm tra ngăn xếp có phần tử
        if self.size == 0:
            print("ngăn xếp rỗng!")
            return
        print("phần tử đỉnh là: ", self.data[-1])
        