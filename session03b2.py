'''
Phân tích lỗi
 Do câu điều kiện if nếu = 0 in ra cảnh báo rồi xuống dòng lệnh dưới và in ra tiền thưởng = 0

Luồng thực thi
 1. Khi vòng lặp for chạy từ employee_number = 1
 2. In dòng Đang xử lý nhân viên 1
 3. Nhập dữ liệu working_days = 0
 4. Điều kiện if sẽ thỏa mãn và in ra cảnh báo rồi thoát khỏi if xuống tiếp
 5. Tính toán bonus_amount
 6. In ra đã gửi email
 7. Rồi lặp lại đến employee_number = 2

Giải pháp
Dùng lệnh continue để bỏ qua các lệnh dưới và tiếp tục thực thi lặp lại
'''

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")
for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")

    working_days = int(input("Nhập số ngày công trong tháng: "))
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghi cả tháng. Không xét duyệt thường.")
        continue

    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiền thường!")
    print("------------------------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thường cho 3 nhân viên!")