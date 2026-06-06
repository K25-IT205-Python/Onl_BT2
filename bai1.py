# BÀI 1. TÍNH LƯƠNG NHÂN VIÊN
print("=== BÀI 1: Tính Lương Nhân Viên ===")
ho_ten = input("Nhập họ tên nhân viên: ")
so_gio = float(input("Nhập số giờ làm việc: "))
luong_moi_gio = float(input("Nhập lương mỗi giờ: "))

luong_thang = so_gio * luong_moi_gio
print(f"Lương tháng của {ho_ten}: {luong_thang:,.0f} VNĐ")
#
