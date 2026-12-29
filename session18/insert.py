"""
THUẬT TOÁN SẮP XẾP CHÈN

"""

numbers = [4, 17, 18, 2, 5]
n= len(numbers)
for i in range(1,n):
    key = numbers[i]
    j = i-1 
    while j>=0 and numbers[j] > key:
        numbers[j+1] = numbers[j]
        j-=1
    numbers[j+1] = key

print("mảng sau khi sắp xếp tăng dần:", numbers)