grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def display_grades(book):
    if len(book) == 0:
        print("Danh sách học sinh đang trống.")
        return

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-" * 70)

    for student in book:
        math_score = student["info"][0]
        english_score = student["info"][1]
        average = (math_score + english_score) / 2

        print(
            f"{student['id']:<6} | "
            f"{student['name']:<20} | "
            f"{math_score:<10} | "
            f"{english_score:<9} | "
            f"{average:.2f}"
        )

    print("-" * 70)


def add_student(book):
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip().upper()

        is_exist = False

        for student in book:
            if student["id"] == student_id:
                is_exist = True
                break

        if is_exist:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    student_name = input("Nhập tên học sinh: ").strip().title()

    while True:
        try:
            math_score = float(input("Nhập điểm Toán: "))

            if 0 <= math_score <= 10:
                break
            else:
                print("Điểm phải từ 0 đến 10.")

        except:
            print("Điểm không hợp lệ.")

    while True:
        try:
            english_score = float(input("Nhập điểm Anh: "))

            if 0 <= english_score <= 10:
                break
            else:
                print("Điểm phải từ 0 đến 10.")

        except:
            print("Điểm không hợp lệ.")

    score_info = (math_score, english_score)

    new_student = {
        "id": student_id,
        "name": student_name,
        "info": score_info
    }

    book.append(new_student)

    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")


def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()

    for student in book:
        if student["id"] == student_id:

            while True:
                try:
                    new_math = float(input("Nhập điểm Toán mới: "))

                    if 0 <= new_math <= 10:
                        break
                    else:
                        print("Điểm phải từ 0 đến 10.")

                except:
                    print("Điểm không hợp lệ.")

            while True:
                try:
                    new_english = float(input("Nhập điểm Anh mới: "))

                    if 0 <= new_english <= 10:
                        break
                    else:
                        print("Điểm phải từ 0 đến 10.")

                except:
                    print("Điểm không hợp lệ.")

            student["info"] = (new_math, new_english)

            print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
            return

    print("Không tìm thấy học sinh.")


def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()

    for index in range(len(book)):
        if book[index]["id"] == student_id:
            del book[index]

            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return

    print("Không tìm thấy học sinh.")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")

        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_grades(grade_book)

            case "2":
                add_student(grade_book)

            case "3":
                update_scores(grade_book)

            case "4":
                delete_student(grade_book)

            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ.")


main()