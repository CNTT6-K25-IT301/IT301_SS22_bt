
"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import (
    make_stock,
    parse_batch,
    first_duplicate,
    import_batch,
    position_of,
    normalize,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu và xử lý các chức năng nhập mã."""
    stock = make_stock()

    # Tập hợp giúp kiểm tra mã đã tồn tại nhanh.
    known = set(stock)

    # Từ điển lưu vị trí mã trong hệ thống.
    positions = {
        code: index
        for index, code in enumerate(stock, start=1)
    }

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, code in enumerate(stock, start=1):
                print(f"{index}. {code}")

            print(f"Có {len(stock)} mã")

        elif choice == "2":
            try:
                text = input("Các mã (cách nhau bởi dấu phẩy): ")
                codes = parse_batch(text)
                duplicate = first_duplicate(codes)

                if duplicate is None:
                    print(f"Lô {len(codes)} mã: không có mã lặp")
                else:
                    first, repeated = duplicate
                    code = codes[repeated - 1]
                    print(
                        f"Lô {len(codes)} mã: mã thứ {repeated} "
                        f"lặp lại mã thứ {first} ({code})"
                    )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                text = input("Các mã (cách nhau bởi dấu phẩy): ")
                codes = parse_batch(text)

                # Kiểm tra toàn bộ lô trước khi nhập để tránh nhập dở dang.
                added, skipped = import_batch(stock, known, codes)

                # Cập nhật vị trí cho các mã mới được thêm.
                for code in stock:
                    if code not in positions:
                        positions[code] = len(positions) + 1

                print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")

                if skipped:
                    print("Mã bị bỏ: " + ", ".join(skipped))

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                text = input("Nhập mã cần tra: ")
                code = normalize(text)
                position = position_of(positions, code)

                if position is None:
                    print(f"Chưa có mã {code}")
                else:
                    print(f"Mã {code} ở vị trí {position}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
