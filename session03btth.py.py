choice = True

while choice:
    staff_num = int(input("Nhập số lượng nhân viên: "))
    
    for staff_count in range(0, staff_num):
        print(f"Nhập thông tin nhân viên số {staff_count + 1}: ")
        staff_name = input("Nhập tên nhân viên: ")
        day = int(input("Nhập số ngày đi làm: "))
        if day > 20:
            rate = "Nhân viên chuyên cần tốt"
        else:
            rate = "Cần cải thiện chuyên cần"

        print(f"""
        ---------------------------
        Nhân viên {staff_count + 1}
        Tên nhân viên: {staff_name}
        Số ngày đi làm: {day}ư
        Đánh giá chuyên cần: {rate}
        ---------------------------
        """)
            

        

    confirm = input("Tiếp tục chương trình? (y/n): ").strip().lower()
    if confirm == "y":
        choice = True
    elif confirm == "n":
        choice = False
        print("Chương trình kết thúc.")