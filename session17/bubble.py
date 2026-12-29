""" 
THUẬT TOÁN SẮP XẾP NỔI BỌT
Ý TƯỞNG : ĐƯA PHẦN TỬ LỚN NHẤT VỀ CUỐI

"""
numbers = [5,7,1,2,8]
n= len(numbers)

for i in range(n-1):
    flag = True
    for j in range(n-1-i):
        if numbers[j]>numbers[j+1]:
            # đổi chỗ
            temp = numbers[j]
            numbers[j] = numbers[j+1]
            numbers[j+1] = temp
            flag = False
    if flag:
        print("mảng đã được sắp xếp")
        break
            
print("numbers",numbers) 
# arr = ["Cúc","Cúc"]
# arr [0] = arr[1]
# arr [1] = arr[0]

        