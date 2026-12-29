""" 
THUẬT TOÁN SẮP XẾP CHỌN

"""
numbers = [0,5,7,1,2,8]
n= len(numbers)
for i in range(n):
    min_index = i
    for j in range(i+1,n):
        # tìm vị trí phần tử nhỏ nhất
        if numbers[min_index]> numbers[j]:
            min_index=j
    if min_index != i:
            temp = numbers[min_index]
            numbers[min_index]= numbers[i]
            numbers[i]= temp
print("numbers", numbers)
    
        
        