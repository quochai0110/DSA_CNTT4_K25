""" 
Mảng _ List
- Khi cấp phát ô nhớ để lưu các phần tử trong mảng thì vị trí chúng phải liền kề nhau
- size (số lượng phần tử trong mảng)
- capacity : sức chứa tối đa của mảng
- Các thao tác làm việc với mảng
    + Thêm phần tử
        + thêm vào cuối : độ phức tạp là 0(1)
        + thêm vào đầu  : độ phức tạp là 0(N)
        + thêm vào vị trí bất kì : độ phức tạp là 0(N)
    + Xóa phần tử
        + xóa ở cuối   : O(1)
        + xóa ở đầu    : O(N)
        + xóa ở vị trí bất kì: O(N)
    + tìm kiếm phần tử : 
        + tìm kiếm tuần tự : O(1) || O(N
    + lọc, sắp xếp : tùy trường hợp dùng giải thuật nào để áp dụng
    + cách tham chiếu tới địa chỉ ô nhớ trong mảng
    + khi lưu giá trị của mảng thì máy tính sẽ lưu 2 cái:
        + 1 là giá trị
        + địa chỉ ô nhớ tham chiếu tới vùng giá trị

"""

numbers_a = [1,2,3]
numbers_b = numbers_a
numbers_a[0] = 11
a = 1
a+=1
b = 1
print("b",b)
print("mảng b", numbers_b)
print("địa chỉ của a và b", id(a))
print("địa chỉ của a và b", id(b))