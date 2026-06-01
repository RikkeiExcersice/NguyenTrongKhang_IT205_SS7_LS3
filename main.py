raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

employees = []

for employee in raw_data.split("|"):
    info = employee.split(";")

    emp_id = info[0].strip().upper()
    name = info[1].strip().title()
    phone = info[2].strip().replace("-", "")
    department = info[3].strip().upper()

    if phone.isdigit():
        phone = "******" + phone[-4:]
    else:
        phone = "Invalid Format"

    employees.append([emp_id, name, phone, department])

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        print("\nDữ liệu gốc:")
        print(raw_data)

    elif choice == "2":
        print("\n===== DANH SÁCH NHÂN VIÊN =====")

        for employee in employees:
            print(f"ID: {employee[0]}")
            print(f"Họ tên: {employee[1]}")
            print(f"Số điện thoại: {employee[2]}")
            print(f"Phòng ban: {employee[3]}")
            print("-" * 30)

    elif choice == "3":
        search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

        found = False

        for employee in employees:
            if employee[0] == search_id:
                print("\n===== THÔNG TIN NHÂN VIÊN =====")
                print(f"ID: {employee[0]}")
                print(f"Họ tên: {employee[1]}")
                print(f"Số điện thoại: {employee[2]}")
                print(f"Phòng ban: {employee[3]}")
                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")