
"""Chương trình menu đọc báo VnExpress."""

from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Hiển thị menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def show_history_menu():
    """Hiển thị menu chọn lịch sử."""
    print("1. Danh sách có thể quay lại")
    print("2. Danh sách có thể tiến tới")


def main():
    reader = Reader()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")

        elif choice == "2":
            text = input("Mã bài: ")

            try:
                result = visit(reader, text)
                print(f"Đang đọc: {result}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                result = go_back(reader)
                print(f"Đang đọc: {result}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                result = go_forward(reader)
                print(f"Đang đọc: {result}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            show_history_menu()

            sub_choice = input("Chọn loại lịch sử (1-2): ").strip()

            if sub_choice == "1":
                items = history(reader, "back")

            elif sub_choice == "2":
                items = history(reader, "forward")

            else:
                print("Lựa chọn không hợp lệ.")
                continue

            # Hiển thị lịch sử, không làm thay đổi dữ liệu.
            if items:
                print(", ".join(items))
            else:
                print("(trống)")

        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 6."
            )


if __name__ == "__main__":
    main()
