# BÀI 8. MÔ PHỎNG ATM
print("=== BÀI 8: Mô Phỏng ATM ===")
so_du = 10000000  # 10 triệu
print(f"Số dư tài khoản: {so_du:,.0f} VNĐ")

while True:
    so_tien = int(input("Nhập số tiền muốn rút (nhập 0 để thoát): "))
    
    if so_tien == 0:
        print(f"Số dư hiện tại: {so_du:,.0f} VNĐ. Tạm biệt!")
        break
    
    if so_tien % 50000 != 0:
        print("Lỗi: Số tiền phải chia hết cho 50.000 VNĐ")
    elif so_tien > so_du:
        print(f"Lỗi: Số dư không đủ. Số dư hiện tại: {so_du:,.0f} VNĐ")
    else:
        so_du -= so_tien
        print(f"Rút tiền thành công! Số dư còn lại: {so_du:,.0f} VNĐ")
#
