"""
THUẬT TOÁN SẮP XẾP CHỌN
Ý TƯỞNG: CHỌN PHẦN TỬ NHỎ NHẤT CỦA MẢNG ĐƯA VỀ ĐẦU

"""

numbers = [9, 7, 8, 2, 4, 5]
n = len(numbers)
min_index = 0
for i in range(n):
    if numbers[min_index] > numbers[i]:
        min_index = i
print(min_index)
temp = numbers[min_index]
numbers[min_index] = numbers[0]
numbers[0]=temp
print(numbers)
    
    