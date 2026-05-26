# Phân tích lỗi:
# Nếu HR nhập mã nhân viên hoặc họ tên rỗng/khoảng trắng,
# hệ thống vẫn có thể tạo hồ sơ sai dữ liệu.
# Cần kiểm tra dữ liệu bằng strip() trước khi in hồ sơ.
# Nếu dữ liệu không hợp lệ phải dùng continue để bỏ qua nhân viên hiện tại.

print("=== HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ ===")

# Vòng lặp xử lý 3 nhân viên
for employee_number in range(1, 4):

    print("\n--- Nhập thông tin nhân viên", employee_number, "---")

    # Nhập dữ liệu
    employee_id = input("Nhập mã nhân viên: ").strip()
    employee_name = input("Nhập họ và tên: ").strip()
    department = input("Nhập phòng ban: ").strip()

    # Kiểm tra dữ liệu hợp lệ
    if employee_id == "" or employee_name == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue

    # In hồ sơ nhân sự
    print("\n===== HỒ SƠ NHÂN SỰ ĐIỆN TỬ =====")
    print("Mã nhân viên :", employee_id)
    print("Họ và tên    :", employee_name)
    print("Phòng ban    :", department)
    print("=================================")

print("\nĐã hoàn tất quá trình khởi tạo hồ sơ cho 3 nhân viên!")
