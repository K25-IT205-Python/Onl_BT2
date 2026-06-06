# BÀI 2. XẾP LOẠI HỌC LỰC
print("=== BÀI 2: Xếp Loại Học Lực ===")
diem_tb = float(input("Nhập điểm trung bình: "))

if diem_tb >= 8:
    xep_loai = "Giỏi"
elif diem_tb >= 6.5:
    xep_loai = "Khá"
elif diem_tb >= 5:
    xep_loai = "Trung bình"
else:
    xep_loai = "Yếu"

print(f"Xếp loại học lực: {xep_loai}")
#
