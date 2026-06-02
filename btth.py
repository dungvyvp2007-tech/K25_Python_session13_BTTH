grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def find_student_by_id(book, student_id):
    for std in book:
        if std["id"].upper() == student_id.strip().upper():
            return std
    return None

def display_grades(book):
    if len(book) == 0:
        print("Hệ thống chưa có dữ liệu học sinh.")
        return
        
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<10} | {'Điểm Anh':<8} | {'ĐTB'}")
    print("-" * 65)
    for std in book:
        math_score, english_score = std["info"]
        avg_score = (math_score + english_score) / 2
        print(f"{std['id']:<6} | {std['name']:<20} | {math_score:<10.1f} | {english_score:<8.1f} | {avg_score:.2f}")
    print("-" * 65)

def add_student(book):
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip()
        if not student_id:
            print("Lỗi: Mã học sinh không được để trống!")
            continue
        if find_student_by_id(book, student_id) is not None:
            print(f"Lỗi: Mã học sinh {student_id.upper()} đã tồn tại! Vui lòng nhập mã khác.")
            continue
        break

    while True:
        name = input("Nhập tên học sinh: ").strip()
        if not name:
            print("Lỗi: Tên học sinh không được để trống!")
            continue
        break

    while True:
        try:
            math_score = float(input("Nhập điểm Toán: "))
            if math_score < 0 or math_score > 10:
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")

    while True:
        try:
            english_score = float(input("Nhập điểm Anh: "))
            if english_score < 0 or english_score > 10:
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")

    new_student = {
        "id": student_id.upper(),
        "name": name.title(),
        "info": (math_score, english_score)
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {student_id.upper()} vào hệ thống!")

def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    student_found = find_student_by_id(book, student_id)
    
    if student_found is None:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {student_id.upper()}!")
        return

    while True:
        try:
            new_math = float(input("Nhập điểm Toán mới: "))
            if new_math < 0 or new_math > 10:
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")

    while True:
        try:
            new_english = float(input("Nhập điểm Anh mới: "))
            if new_english < 0 or new_english > 10:
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")

    student_found["info"] = (new_math, new_english)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {student_found['id']}!")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip()
    student_found = find_student_by_id(book, student_id)
    
    if student_found is None:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {student_id.upper()}!")
        return

    book.remove(student_found)
    print(f"Thành công: Đã xóa hồ sơ học sinh {student_id.upper()} khỏi hệ thống!")

while True:
    print("""\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================""")
    choice = input("Chọn chức năng (1-5): ").strip()
    print()

    if choice == "1":
        display_grades(grade_book)
    elif choice == "2":
        add_student(grade_book)
    elif choice == "3":
        update_scores(grade_book)
    elif choice == "4":
        delete_student(grade_book)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5!")