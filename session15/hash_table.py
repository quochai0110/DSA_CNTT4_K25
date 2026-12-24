def hash(msv):
    total = 0
    # ABC
    # BAC
    for char in msv: 
        total = total*31 + ord(char)
        """ 
        TOTAL = 0 X 31 + 65 
        TOTAL = 65X31 + 66 
        ...........
        TOTAL = 0X31 + 66
        TOTAL = 66 X 31 + 65
        """
    index = total % 8
    print("TOTAL", total)
    return index
    
# print(hash("msv01"))
# print(hash("msv15"))
# print(hash("ABC"))
# ORDINAL
print("assci", ord("A"))
print(hash("ABC"))
print(hash("BAC"))

    