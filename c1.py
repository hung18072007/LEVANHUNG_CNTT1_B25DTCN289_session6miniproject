laptop = 0
phone = 0
tablet = 0

while True:
    print("\n----------------------------------")
    print("=== HỆ THỐNG QUẢN LÝ KHO CÔNG NGHỆ ===")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")
    
    # Sử dụng end="" để con trỏ nhập liệu nằm cùng dòng với thông báo
    print("Mời bạn nhập lựa chọn (0-4): ", end="")
    choice = input()

    if choice == "0":
        print("Đang thoát hệ thống... Tạm biệt!")
        break
    elif choice == "1":
        print("\n--- BÁO CÁO CHI TIẾT ---")
        
        danh_sach_kho = [("Laptop", laptop), ("Phone ", phone), ("Tablet", tablet)]
        
        for ten_hang, so_luong in danh_sach_kho:
            print(f"{ten_hang} ({so_luong}): ", end="")
            for i in range(so_luong):
                print("*", end="")
            print()

    elif choice == "2":
        print("\n--- NHẬP KHO ---")
        
        while True:
            print("1-Laptop, 2-Phone, 3-Tablet. Chọn mặt hàng nhập (1-3): ", end="")
            loai = input()
            if loai == "1" or loai == "2" or loai == "3":
                break
            else:
                print("[LỖI] Mã hàng không hợp lệ! Vui lòng chọn lại từ 1 đến 3.")

        while True:
            print("Nhập số lượng cần thêm: ", end="")
            qty_input = input()
            if qty_input.isdigit():
                qty = int(qty_input)
                break
            else:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")

        if loai == "1":
            laptop += qty
            print(f"Đã nhập thành công {qty} Laptop vào kho.")
        elif loai == "2":
            phone += qty
            print(f"Đã nhập thành công {qty} Phone vào kho.")
        elif loai == "3":
            tablet += qty
            print(f"Đã nhập thành công {qty} Tablet vào kho.")

    elif choice == "3":
        print("\n--- XUẤT KHO ---")

        while True:
            print("1-Laptop, 2-Phone, 3-Tablet. Chọn mặt hàng xuất (1-3): ", end="")
            loai = input()
            if loai == "1" or loai == "2" or loai == "3":
                break
            else:
                print("[LỖI] Mã hàng không hợp lệ! Vui lòng chọn lại từ 1 đến 3.")
        while True:
            print("Nhập số lượng cần xuất: ", end="")
            qty_input = input()
            if qty_input.isdigit():
                qty = int(qty_input)
                break
            else:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")

        if loai == "1":
            if qty > laptop:
                print(f"[THẤT BẠI] Không đủ hàng! Hiện trong kho chỉ còn {laptop} Laptop.")
            else:
                laptop -= qty
                print(f"Xuất kho thành công {qty} Laptop.")
        elif loai == "2":
            if qty > phone:
                print(f"[THẤT BẠI] Không đủ hàng! Hiện trong kho chỉ còn {phone} Phone.")
            else:
                phone -= qty
                print(f"Xuất kho thành công {qty} Phone.")
        elif loai == "3":
            if qty > tablet:
                print(f"[THẤT BẠI] Không đủ hàng! Hiện trong kho chỉ còn {tablet} Tablet.")
            else:
                tablet -= qty
                print(f"Xuất kho thành công {qty} Tablet.")

    elif choice == "4":
        print("\n--- DANH SÁCH CẢNH BÁO ---")
        if laptop >= 10 and phone >= 10 and tablet >= 10:
            print("Tất cả mặt hàng đều đủ định mức an toàn (>= 10 sản phẩm).")
        else:
            danh_sach_kho = [("Laptop", laptop), ("Phone", phone), ("Tablet", tablet)]
            for ten_hang, so_luong in danh_sach_kho:
                if so_luong < 10:
                    print(f"[CẢNH BÁO] Mặt hàng {ten_hang} sắp hết (Chỉ còn {so_luong} sản phẩm)")

    # XỬ LÝ KHI NHẬP SAI MENU CHÍNH
    else:
        print("[LỖI] Lựa chọn không hợp lệ, vui lòng chỉ nhập các số từ 0 đến 4!")