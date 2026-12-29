"""

THUẬT TOÁN SẮP XẾP CHÈN

"""

numbers = [3, 7, 11, 4, 6, 8]
n= len(numbers)

for i in range (1,n):
    
    key = numbers[i]
    j = i - 1
    while j>= 0 and numbers[j] > key:
        numbers[j+1] = numbers[j]
        j -= 1
    numbers[j+1] = key
print("mảng sau khi sắp xếp:", numbers)
        
