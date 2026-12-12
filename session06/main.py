a = "hoa"
b = "hoa"

numbers_1 = [1,2,3]
# numbers_2 = [1,2,3]
numbers_2 = numbers_1
numbers_1[1] = 22 
print ("numbers_2", numbers_2)


print("địa chỉ lưu biến a là : ", id(a))
print("địa chỉ lưu biến b là : ", id(b))
print("địa chỉ lưu mảng danh sách 1 là : ", id(numbers_1))
print("địa chỉ lưu mảng danh sách 2 là : ", id(numbers_2))
