# BÀI 12. TÍNH GIAI THỪA
print("=== BÀI 12: Tính Giai Thừa ===")
n = int(input("Nhập số nguyên dương n: "))

if n < 0:
    print("Vui lòng nhập số nguyên dương!")
else:
    giai_thua = 1
    for i in range(1, n + 1):
        giai_thua *= i
    
    print(f"Giai thừa của {n} là: {giai_thua}")
#
