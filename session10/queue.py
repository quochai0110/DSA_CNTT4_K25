""" 
HÀNG ĐỢI: QUEUE _ FIFO : VÀO TRƯỚC RA TRƯỚC 

"""
class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.rear  = -1
        
    # Thêm phần tử vào hàng đợi
    def enqueue(self, value):
        # kiểm tra hàng đợi có còn chỗ trống k
        if self.rear == self.capacity - 1:
            print("hàng đợi đã đầy")
            return
        self.rear += 1
        self.data[self.rear] = value
    # Xóa phần tử trong hàng đợi 
    def dequeue (self,value):
        #  kiểm tra hàng đợi có phần tử nào hay không?
        if self.rear == -1:
            print("hàng đợi không có phần tử")
            return
        self.data[self.front] = None
        self.front += 1
""" 
HÀNG ĐỢI VÒNG
HÀNG ĐỢI ƯU TIÊN

"""