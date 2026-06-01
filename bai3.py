sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
note = ""
order_code = ""

while True:

    print("\n+=====================================+")
    print("| HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB      |")
    print("+=====================================+")
    print("| 1. Nhập dữ liệu đơn hàng            |")
    print("| 2. Chuẩn hóa mã đơn hàng            |")
    print("| 3. Ẩn số điện thoại khách hàng      |")
    print("| 4. Tìm kiếm và thay thế từ khóa     |")
    print("| 5. Thoát                            |")
    print("+=====================================+")

    choice = input("Chọn chức năng: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    # ==========================
    # CHỨC NĂNG 1
    # ==========================
    if choice == 1:

        sender_name = input("Tên người gửi: ")
        if not sender_name.strip():
            print("Tên người gửi không được bỏ trống")
            continue

        sender_phone = input("SĐT người gửi: ")
        if not sender_phone.strip():
            print("SĐT người gửi không được bỏ trống")
            continue

        pickup_address = input("Địa chỉ lấy hàng: ")
        if not pickup_address.strip():
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        receiver_name = input("Tên người nhận: ")
        if not receiver_name.strip():
            print("Tên người nhận không được bỏ trống")
            continue

        receiver_phone = input("SĐT người nhận: ")
        if not receiver_phone.strip():
            print("SĐT người nhận không được bỏ trống")
            continue

        delivery_address = input("Địa chỉ giao hàng: ")
        if not delivery_address.strip():
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        order_code = input("Mã đơn hàng: ")
        if not order_code.strip():
            print("Mã đơn hàng không được bỏ trống")
            continue

        note = input("Ghi chú giao hàng: ")
        if not note.strip():
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        print("\n===== BÁO CÁO ĐƠN HÀNG =====")

        print(
            "Tên người gửi:",
            sender_name.strip().title()
        )

        print(
            "Tên người nhận:",
            receiver_name.strip().title()
        )

        print(
            "Địa chỉ lấy hàng:",
            pickup_address.strip()
        )

        print(
            "Địa chỉ giao hàng:",
            delivery_address.strip()
        )

        print(
            "Ghi chú:",
            note.strip()
        )

        print(
            "Độ dài ghi chú:",
            len(note.strip())
        )

        print(
            "Số từ:",
            len(note.strip().split())
        )

        print(
            "Ghi chú chữ thường:",
            note.strip().lower()
        )

        print(
            "Ghi chú chữ hoa:",
            note.strip().upper()
        )

    # ==========================
    # CHỨC NĂNG 2
    # ==========================
    elif choice == 2:

        if not order_code.strip():
            print("Chưa có mã đơn hàng")
            continue

        new_code = order_code.strip().upper()
        new_code = new_code.replace(" ", "-")

        if not new_code.startswith("GRAB-"):
            new_code = "GRAB-" + new_code

        print("Mã đơn hàng ban đầu:", order_code)
        print("Mã đơn hàng chuẩn hóa:", new_code)

    # ==========================
    # CHỨC NĂNG 3
    # ==========================
    elif choice == 3:

        if not sender_phone.strip() or not receiver_phone.strip():
            print("Chưa có dữ liệu số điện thoại")
            continue

        if not sender_phone.isdigit():
            print("Số điện thoại người gửi không hợp lệ")
            continue

        if len(sender_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        if not receiver_phone.isdigit():
            print("Số điện thoại người nhận không hợp lệ")
            continue

        if len(receiver_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        hidden_sender = (
            sender_phone[:3]
            + "*****"
            + sender_phone[-2:]
        )

        hidden_receiver = (
            receiver_phone[:3]
            + "*****"
            + receiver_phone[-2:]
        )

        print("SĐT người gửi:", hidden_sender)
        print("SĐT người nhận:", hidden_receiver)

    # ==========================
    # CHỨC NĂNG 4
    # ==========================
    elif choice == 4:

        if not note.strip():
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        old_keyword = input(
            "Nhập từ khóa cần tìm: "
        )

        new_keyword = input(
            "Nhập từ khóa thay thế: "
        )

        count = note.count(old_keyword)

        if count == 0:

            print(
                "Không tìm thấy từ khóa"
            )

        else:

            new_note = note.replace(
                old_keyword,
                new_keyword
            )

            print(
                "Số lần xuất hiện của từ khóa:",
                count
            )

            print(
                "Ghi chú sau khi thay thế:"
            )

            print(new_note)

    # ==========================
    # CHỨC NĂNG 5
    # ==========================
    elif choice == 5:

        print("Thoát chương trình")
        break