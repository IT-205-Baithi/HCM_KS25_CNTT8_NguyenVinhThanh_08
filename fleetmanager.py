car_list = [
    {
        "id": "XE001",
        "plate": "29C-12345",
        "standard": 12.0,
        "km": 500,
        "fuel": 65,
        "difference": 5.0,
        "status": "Tiêu hao cao"
    }
]

def show_car_fleet(car_list):
    if len(car_list) == 0:
        print("Danh sách xe trống!")
        return

    for car in car_list:
        print(f"""
Mã xe: {car["id"]}
Biển số: {car["plate"]}
Định mức lý thuyết: {car["standard"]}
Tổng km: {car["km"]}
Nhiên liệu tiêu thụ: {car["fuel"]}
Chênh lệch tiêu hao: {car["difference"]}
Trạng thái: {car["status"]}
-------------------------
""")


def add_car_fleet(car_list):
    car_id = input("Nhập mã xe: ").strip()

    if car_id == "":
        print("Mã xe không được để trống!")
        return

    for car in car_list:
        if car["id"] == car_id:
            print("Mã xe đã tồn tại!")
            return

    car_plate = input("Nhập biển số xe: ")
    car_standard = float(input("Nhập định mức lý thuyết: "))
    car_km = int(input("Nhập tổng km đã chạy: "))
    car_fuel = float(input("Nhập nhiên liệu tiêu thụ: "))
    car_difference = float(input("Nhập chênh lệch tiêu hao: "))
    car_status = input("Nhập trạng thái: ")

    car_list.append({
        "id": car_id,
        "plate": car_plate,
        "standard": car_standard,
        "km": car_km,
        "fuel": car_fuel,
        "difference": car_difference,
        "status": car_status
    })

    print("Thêm xe thành công!")


def update_trip_log(car_list):
    car_id = input("Nhập mã xe cần cập nhật: ")

    for car in car_list:
        if car["id"] == car_id:
            add_km = int(input("Nhập số km chạy thêm: "))
            add_fuel = float(input("Nhập nhiên liệu tiêu thụ thêm: "))

            car["km"] += add_km
            car["fuel"] += add_fuel

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy xe!")


def delete_car(car_list):
    car_id = input("Nhập mã xe cần xóa: ")

    for car in car_list:
        if car["id"] == car_id:
            car_list.remove(car)
            print("Xóa xe thành công!")
            return

    print("Không tìm thấy xe!")


def search_car(car_list):
    keyword = input("Nhập mã xe hoặc biển số: ").lower()

    found = False

    for car in car_list:
        if keyword in car["id"].lower() or keyword in car["plate"].lower():
            found = True

            print(f"""
Mã xe: {car["id"]}
Biển số: {car["plate"]}
Định mức lý thuyết: {car["standard"]}
Tổng km: {car["km"]}
Nhiên liệu tiêu thụ: {car["fuel"]}
Chênh lệch tiêu hao: {car["difference"]}
Trạng thái: {car["status"]}
-------------------------
""")

    if not found:
        print("Không tìm thấy xe!")


while True:
    print("""
======== QUẢN LÝ ĐỘI XE ========
1. Hiển thị danh sách đội xe
2. Bổ sung xe mới vào đội
3. Cập nhật nhật ký hành trình
4. Xóa xe khỏi đội quản lý
5. Tìm kiếm phương tiện
6. Thống kê hiệu suất hạm đội
7. Phân loại hiệu suất tự động
8. Thoát chương trình
================================
""")

    user_choice = input("Vui lòng nhập từ 1 - 8: ")

    if user_choice == "1":
        show_car_fleet(car_list)

    elif user_choice == "2":
        add_car_fleet(car_list)

    elif user_choice == "3":
        update_trip_log(car_list)

    elif user_choice == "4":
        delete_car(car_list)

    elif user_choice == "5":
        search_car(car_list)

    elif user_choice == "8":
        print("CẢM ƠN ĐÃ SỬ DỤNG FLEET MANAGER")
        break

    else:
        print("Lựa chọn không hợp lệ!")