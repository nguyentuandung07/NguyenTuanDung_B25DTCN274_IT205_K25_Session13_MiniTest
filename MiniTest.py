parking = [
    {'id': 1, 'type': 'Xe may', 'owner': 'Nguyen Van A'},
    {'id': 2, 'type': 'O to', 'owner': 'Tran Van B'},
]

while True:
    print(
        f"{'='*30}\n"
        "Quản lý bãi xe - SMART PARKING\n"
        f"{'='*30}\n"
        "1. Thêm xe mới\n"
        "2. Hiển thị danh sách\n"
        "3. Tìm kiếm theo ID\n"
        "4. Xóa xe khỏi bãi\n"
        "5. Thoát\n"
        f"{'='*30}\n"
    )

    choice = input("> Chọn chức năng (1-5): ")

    if not choice.isdigit() or not (1 <= int(choice) <= 5):
        print("Vui lòng nhập số từ 1 đến 5.")
        continue

    choice = int(choice)

    match choice:
        case 1:
            new_id = parking[-1]['id'] + 1 if parking else 1
            while True:
                new_type = input("Nhập loại xe: ").strip()
                if new_type:
                    break
                print("Loại xe không được để trống. Vui lòng nhập lại.")
            while True:
                new_owner = input("Nhập tên chủ xe: ").strip()
                if new_owner:
                    break
                print("Tên chủ xe không được để trống. Vui lòng nhập lại.")
            parking.append({'id': new_id, 'type': new_type, 'owner': new_owner})
            print(f"Đã thêm xe mới với ID {new_id}.")
        case 2:
            if not parking:
                print("Bãi xe hiện đang trống!")
            else:
                print("Danh sách xe:")
                for car in parking:
                    print(f"ID: {car['id']}, Loại: {car['type']}, Chủ xe: {car['owner']}")
        case 3:
            search_id = input("Nhập ID xe cần tìm: ").strip()
            if not search_id.isdigit():
                print("ID không hợp lệ. Vui lòng nhập số.")
                continue
            search_id = int(search_id)
            found = False
            for car in parking:
                if car['id'] == search_id:
                    print(f"Thông tin xe ID {search_id}:")
                    print(f"Loại: {car['type']}")
                    print(f"Chủ xe: {car['owner']}")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy xe có ID {search_id}!")
        case 4:
            delete_id = input("Nhập ID xe cần xóa: ").strip()
            if not delete_id.isdigit():
                print("ID không hợp lệ. Vui lòng nhập số.")
                continue
            delete_id = int(delete_id)
            for i, car in enumerate(parking):
                if car['id'] == delete_id:
                    del parking[i]
                    print(f"Đã xóa xe ID {delete_id} thành công!")
                    break
            else:
                print("Không tìm thấy xe để xóa!")
        case 5:
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")