numbers =  [10, 20, 30, 40]
print(f"giá trị phần tử đầu tiên numbers [0] là ", id(numbers[0]))
print(f"giá trị phần tử thứ 2 numbers [1] là ", id(numbers[1]))
print(f"giá trị phần tử thứ 3 numbers [2] là ", id(numbers[2]))
""" 
máy tính sẽ cấp phát ô nhớ để lưu
1. biến numbers = 40 byte
2. cấp phát ô nhớ để lưu [10, 20, 30, 40]
    1 số nguyên cấp phát 8 byte để lưu
    
    = 40 + 4 x 8  = 72 

"""
""" 
    1. size : số lượng phần tử hiện tại có trong mảng
    2. capacity : sức chứa của mảng 
    
    id = base + i x 320 
"""
# print("sức chứa của mảng là :", numbers.__sizeof__())

""" 
    CÁC THAO TÁC LÀM VIỆC VỚI MẢNG
    1. THÊM PHẦN TỬ VÀO MẢNG
        + THÊM VÀO CUỐI:  độ phức tạp O(1)
        + THÊM VÀO ĐẦU :  O(N) vì phải dịch các phần tử sang phải 
        + THÊM VÀO VỊ TRÍ BẤT KÌ : O(N)
    2. XÓA PHẦN TỬ TRONG MẢNG
        + XÓA CUỐI : 0(1)
        + XÓA ĐẦU  : O(N) dịch các phần tử sang bên trái
        + XÓA VỊ TRÍ BẤT KÌ : O(N)
    3. TÌM KIẾM PHẦN TỬ :
        + TÌM KIẾM TUYẾN TÍNH : 0(N)
            + TỐT NHẤT        : 0(1)
            + TRUNG BÌNH      : O(N)
            + XẤU NHẤT        : O(N)
        + TÌM KIẾM NHỊ PHÂN   : O(LOGN)
    4. SẮP XẾP :
        + TÙY CHỌN GIẢI THUẬT SẮP XẾP
    
"""

