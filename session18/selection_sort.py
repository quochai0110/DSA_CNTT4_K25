""" 
THUẬT TOÁN SẮP XẾP CHỌN:


"""
numbers = [4,17,18,2,5]
# hoán đổi phần tử nhỏ nhất với phần tử đầu tiên
n = len(numbers)
min_index = 0
for i in range(n):
    
    if numbers[i] < numbers[min_index]:
        min_index = i
temp = numbers[min_index]
numbers[min_index] = numbers[0]
numbers[0] = temp
print(numbers)
        
        