'''
Input
    employee_id (mã nhân viên) string(chuỗi)
    full_name   (tên nhân viên) string(chuỗi)
    department  (phòng ban) string(chuỗi)

Output
    Nếu trường hợp hợp lệ: hiển thị phiếu hồ sơ
    Nếu trường hợp lỗi: cảnh báo dữ liệu lỗi

Giải pháp
 Dùng strip() để loại bỏ khoảng trống dữ liệu ở đầu, cuối và bắt cả 2 bẫy dữ liệu nếu người dùng nhập trống
 Cùng với điều kiện or để kiểm tra chỉ cần 1 trong 2 dữ liệu vừa nhập có chỗ trống báo lỗi
'''

count = 0

while count < 3:
    print(f"Nhân viên thứ {count + 1}")
    
    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập tên nhân viên: ")
    department = input("Nhập phòng ban công tác: ")
    
    if not employee_id.strip() or not full_name.strip():
        print("[CẢNH BÁO]: Dữ liệu không hợp lệ! Hủy bỏ tạo hồ sơ này")
        continue
    
    valid_id = employee_id.strip()
    valid_name = full_name.strip()
    valid_dept = department.strip()

    count += 1
    print(f"""
----------------------------------------
          PHIẾU HỒ SƠ NHÂN VIÊN {count + 1}  

          Mã nhân viên:  {valid_id}
          Tên nhân viên: {valid_name}
          Phòng ban:      {valid_dept}
----------------------------------------
""")