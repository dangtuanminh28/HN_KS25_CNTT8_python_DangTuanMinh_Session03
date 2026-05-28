'''
Phân tích
Input
 Nhận từ input() int(số nguyên) từ người dùng nhập vào số lượng muốn nhập
Output
 Nếu số <= 0: Báo lỗi nhập lại số lớn hơn
 Nếu số > 0: Hiển thị số lượng vừa nhập

Giải pháp 1: khai báo boolean is_done = True
- Gán biến trên điều kiện while, nếu như nhập số <= 0 thì biến vẫn giữ bằng True cho đến khi nhập > 0 thì sẽ chuyển biến thành False thoát câu lệnh
- Ngắn gọn, dễ hiểu, dễ đọc
Giải pháp 2: dùng điều kiện while staff_count <= 0
- Tạo biến ban đầu staff_count = 0 rồi gán điều kiện while cho đến khi nào người dùng nhập > 0 thì mới thoát khỏi lệnh if
- Phải khai báo biến trước điều kiện, hơi logic

--> Dùng giải pháp 1
'''


is_done = True
print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

while is_done:
    staff_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    if staff_count == 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn ")
        
    elif staff_count < 0:
        print(f"[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0")
        
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {staff_count} nhân sự mới")
        is_done = False

print("CHƯƠNG TRÌNH KẾT THÚC")