"""

HỆ THỐNG NHÀ THUỐC AN KHANG
LƯU THÔNG TIN ĐƠN THUỐC CỦA KHÁCH HÀNG DƯỚI DẠNG LIST

"""

# don_thuoc = [
#     ["MÃ ĐƠN 1","SDT",["TÊN THUỐC 1 - SỐ LƯỢNG","TÊN THUỐC 2 - SỐ LƯỢNG"]],
#     ["MÃ ĐƠN 2","SDT",["TÊN THUỐC 1 - SỐ LƯỢNG","TÊN THUỐC 2 - SỐ LƯỢNG"]]
# ]
ma_don = {
    "DT001": ["tên thuốc a _ 5", "tên thuốc aa_ 6"],
    "DT002": ["tên thuốc b _ 3", "tên thuốc aaa_ 9"],
    "DT003": ["tên thuốc c _ 2", "tên thuốc abc_ 1"],
    "DT004": ["tên thuốc d _ 1", "tên thuốc hhh_ 4"],
}
sdt = {
    "0123456789": ["DT001", "DT004"], 
    "0987654321": ["DT003", "DT002"]}
# KHÁCH HÀNG VÀO MUA

""" 
1. TẠO ĐƠN MỚI 
 MÃ_ĐƠN_MỚI  = "DTXXXX"
 

"""
MA_DON_MOI = "DTXXXX"
ma_don[MA_DON_MOI] = []
# nhập các thuốc và số lượng
don_thuoc_moi = "paradon-5"
ma_don[MA_DON_MOI].append(don_thuoc_moi)
# nhập số điện thoại 
new_phone = "0987654321"
# trong trường hợp người này đã mua rồi
if sdt[new_phone]:
    sdt[new_phone].append(MA_DON_MOI)
    # return
# trường hợp khách hàng mua lần đầu!
sdt[new_phone] =[]
sdt[new_phone].append(MA_DON_MOI)

