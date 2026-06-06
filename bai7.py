# BÀI 7. THỐNG KÊ DOANH THU TUẦN
print("=== BÀI 7: Thống Kê Doanh Thu Tuần ===")
doanh_thu = []

for ngay in range(1, 8):
    doanh_thu_ngay = float(input(f"Nhập doanh thu ngày {ngay}: "))
    doanh_thu.append(doanh_thu_ngay)

tong_doanh_thu = sum(doanh_thu)
doanh_thu_tb = tong_doanh_thu / 7
doanh_thu_max = max(doanh_thu)
doanh_thu_min = min(doanh_thu)

print(f"\nTổng doanh thu tuần: {tong_doanh_thu:,.0f} VNĐ")
print(f"Doanh thu trung bình: {doanh_thu_tb:,.0f} VNĐ")
print(f"Doanh thu cao nhất: {doanh_thu_max:,.0f} VNĐ")
print(f"Doanh thu thấp nhất: {doanh_thu_min:,.0f} VNĐ")
#
