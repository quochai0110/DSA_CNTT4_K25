numbers = [4,17,18,2,5]
n= len(numbers)
for i in range(n):
    min_ixd = i
    for j in range(i+1,n):
        if numbers[j] < numbers[min_ixd]:
            min_ixd = j
    if min_ixd != i:
        temp = numbers[i]
        numbers[i] = numbers[min_ixd]
        numbers[min_ixd] = temp
print(numbers)