# Chức năng 1: Nhập tổng tiền ban đầu
tong_tien = int(input("Nhập tổng tiền hóa đơn (VND): "))

# Chức năng 2: Tính số tiền giảm giá
if tong_tien >= 500000:
    giam_gia = tong_tien * 0.10 
else:
    giam_gia = 0 

# Chức năng 3: Tính số tiền phải trả và in kết quả
phai_tra = tong_tien - giam_gia

print(f"Số tiền giảm giá: {int(giam_gia)} VND")
print(f"Số tiền khách phải trả: {int(phai_tra)} VND")