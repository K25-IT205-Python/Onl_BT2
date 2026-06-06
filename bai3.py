# BÀI 3. TÍNH TIỀN HÓA ĐƠN SẢN PHẨM
print("=== BÀI 3: Tính Tiền Sản Phẩm ===")
don_gia = float(input("Nhập đơn giá sản phẩm: "))
so_luong = int(input("Nhập số lượng sản phẩm: "))

tong_tien = don_gia * so_luong

if tong_tien > 500000:
    giam_gia = tong_tien * 0.1
    tong_tien_sau_giam = tong_tien - giam_gia
    print(f"Tổng tiền: {tong_tien:,.0f} VNĐ")
    print(f"Giảm giá 10%: {giam_gia:,.0f} VNĐ")
    print(f"Tổng tiền phải trả: {tong_tien_sau_giam:,.0f} VNĐ")
else:
    print(f"Tổng tiền phải trả: {tong_tien:,.0f} VNĐ")
#
