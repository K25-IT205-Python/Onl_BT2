# BÀI 6. ĐĂNG NHẬP HỆ THỐNG
print("=== BÀI 6: Đăng Nhập Hệ Thống ===")
username_dung = "admin"
password_dung = "123456"

for lan_thu in range(1, 4):
    username = input(f"Lần {lan_thu}: Nhập username: ")
    password = input("Nhập password: ")
    
    if username == username_dung and password == password_dung:
        print("Đăng nhập thành công!")
        break
    else:
        print(f"Sai username hoặc password! Còn {3 - lan_thu} lần thử")
else:
    print("Bạn đã nhập sai 3 lần, tài khoản bị khóa!")
#
