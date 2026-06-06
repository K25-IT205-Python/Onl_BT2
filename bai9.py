# BÀI 9. QUẢN LÝ QUÁN CÀ PHÊ MINI
print("=== BÀI 9: Quản Lý Quán Cà Phê Mini ===")
menu = {
    1: ("Cà phê", 25000),
    2: ("Trà sữa", 35000),
    3: ("Nước cam", 30000)
}

print("Menu:")
for key, (ten_mon, gia) in menu.items():
    print(f"{key}. {ten_mon}: {gia:,} VNĐ")

tong_tien = 0

while True:
    lua_chon = int(input("Chọn món (1-3) hay 0 để thanh toán: "))
    
    if lua_chon == 0:
        break
    
    if lua_chon in menu:
        so_luong = int(input(f"Nhập số lượng {menu[lua_chon][0]}: "))
        tong_tien += menu[lua_chon][1] * so_luong
        print(f"Đã thêm {so_luong} {menu[lua_chon][0]}")
    else:
        print("Lựa chọn không hợp lệ!")

print(f"Tổng hóa đơn: {tong_tien:,.0f} VNĐ")

if tong_tien > 100000:
    giam_gia = tong_tien * 0.1
    tong_tien_sau_giam = tong_tien - giam_gia
    print(f"Giảm giá 10%: {giam_gia:,.0f} VNĐ")
    print(f"Tổng tiền phải trả: {tong_tien_sau_giam:,.0f} VNĐ")
else:
    print(f"Tổng tiền phải trả: {tong_tien:,.0f} VNĐ")
#
