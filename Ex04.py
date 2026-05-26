'''
while True + break

khong yeu cau khai bao bien moi vo nghia truoc vong lap , tranh lap input va kiem soat in thong bao loi
sau khi nguoi dung nhap sai o luong tiep theo

'''

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while True:
    new_employees_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))


    if new_employees_count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")

    else:
        print(f"\n[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {new_employees_count} nhân sự mới!")
        break

print("--- CHƯƠNG TRÌNH KẾT THÚC ---")