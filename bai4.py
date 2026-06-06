# BÀI 4. TÍNH TỔNG TỪ 1 ĐẾN N
print("=== BÀI 4: Tính Tổng Từ 1 Đến N ===")
n = int(input("Nhập số nguyên dương n: "))

if n < 1:
    print("Vui lòng nhập số nguyên dương!")
else:
    tong = sum(range(1, n + 1))
    print(f"Tổng các số từ 1 đến {n}: {tong}")
#
