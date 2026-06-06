# BÀI 13. TRÒ CHƠI ĐOÁN SỐ
print("=== BÀI 13: Trò Chơi Đoán Số ===")
so_bi_mat = 7
lan_doan = 0

while True:
    so_doan = int(input("Đoán số bí mật (từ 1-10): "))
    lan_doan += 1
    
    if so_doan == so_bi_mat:
        print(f"Chúc mừng! Bạn đoán đúng sau {lan_doan} lần thử")
        break
    elif so_doan < so_bi_mat:
        print("Số bí mật lớn hơn, thử lại!")
    else:
        print("Số bí mật nhỏ hơn, thử lại!")
#
