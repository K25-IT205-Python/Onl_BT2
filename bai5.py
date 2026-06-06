# BÀI 5. ĐẾM SỐ CHIA HẾT CHO 3
print("=== BÀI 5: Đếm Số Chia Hết Cho 3 ===")
n = int(input("Nhập n: "))

if n < 1:
    print("Vui lòng nhập số nguyên dương!")
else:
    dem = 0
    for i in range(1, n + 1):
        if i % 3 == 0:
            dem += 1
    
    print(f"Có {dem} số từ 1 đến {n} chia hết cho 3")
#
