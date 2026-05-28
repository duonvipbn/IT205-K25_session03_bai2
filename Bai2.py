'''
Phân Tích
Khi chạy vòng lặp for employee_number in range(1, 4) sẽ lặp lại 3 lần

employee_number = 1:
Nhập: working_days = 20
Kiểm tra điều kiện if working_days == 0: Sai.
Hệ thống bỏ qua khối lệnh if, chạy xuống dưới:
Tính thưởng: bonus_amount = 20 * 200000 = 4000000
In ra nhận tiền


employee_number = 2:
Nhập: working_days = 0
Kiểm tra điều kiện if working_days == 0: Đúng
Hệ thống nhảy vào khối lệnh if:
In ra cảnh báo

Sau khi chạy if không có lệnh điều chương trình chạy xuống các dòng lệnh tiếp
Tính thưởng: bonus_amount = 0 * 200000 = 0
In ra nhận tiền



employee_number = 3:
Nhập và chạy tương tự như nhân viên 1 hoặc 2 tùy số ngày công nhập vào.



Kết luận:


Thiếu từ continue bên trong khối lệnh if, hệ thống sau khi in cảnh báo vẫn tiếp tục chạy xuống phần tính tiền và gửi email cho nhân viên có 0 ngày công

Để bỏ qua các câu lệnh phía dưới phải sử dụng lệnh continue trong  if

'''

for employee_number in range(1, 4):
    print("nhan vien so ", employee_number)
    
    working_days = int(input("Nhap so ngay cong trong thang: "))
    
    if working_days == 0:
        print("Nhan vien nghi ca thang Khong xet duyet thuong")
        continue
        
    bonus_amount = working_days * 200000
    print("Chuc mung nhan duoc", bonus_amount, "VND tien thuong!")

