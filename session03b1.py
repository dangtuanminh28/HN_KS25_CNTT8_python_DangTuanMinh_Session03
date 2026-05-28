'''
Phân tích lỗi
Do total_budget bị gán = 0 nên mỗi lần chạy sẽ xóa dữ liệu trước nhập về = 0
Nên nó chỉ giữ kết quả cuối cùng

Dò luồng thực thi
 Ví dụ có 3 nhân viên 100k , 300k, 500k
- Đầu tiên in dòng chữ tiêu đề
- Lần lặp 1  (employee_number = 1 và nhập salary = 100 )
    total_budget = 0
    salary = 100
    -> total_budget = 100 = 0 + 100

- Lần lặp 2  (employee_number = 2 và nhập salary = 300 )
    total_budget = 0 (bị reset lại = 0)
    salary = 300
    -> total_budget = 300 = 0 + 300

- Lần lặp 3  (employee_number = 3 và nhập salary = 500 )
    total_budget = 0 (bị reset lại = 0)
    salary = 500
    -> total_budget = 500 = 0 + 500

- Kết quả cuối in ra total_budget = 500
'''

#Sửa lại
print("- PHẦN MỀM TỈNH TỔNG QUỸ LƯƠNG")
total_budget = 0

for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input(" Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary

print(" KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")
