grade_book = [
    {"STT": 1,"id": "SV01", "name": "Nguyến Van A", "info": (8.5, 7.0)},
    {"STT": 2,"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(grade_book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Ma SV':<7}| {'Ten Hoc Sinh':<15}| {'Diem Toan':<10}| {'Diem Anh':<10} | DTB")
    print("-" * 60)
    for student in grade_book:
        math_score, english_score = student["info"]
        avg = (math_score + english_score) / 2
        print(f"{student['id']:<7}| {student['name']:<15}| {math_score:<10}| {english_score:<10}| {avg:.2f}")
    print("-" * 60);

def add_student(grade_book):
    while True:
        check = False
        input_id = input('Nhập mã sinh viên mới: ').upper()
        for student in grade_book:
            if student['id'] == input_id:
                check = True
                print('ID đã tồn tại!')
                break
        if not check:
            break
    input_name = input('Nhập tên sinh viên mới: ').title()
    input_math = float(input('Nhập điểm toán: '))
    input_eng = float(input('Nhập điểm anh: '))
    new_student = {
        "STT": 1 if len(grade_book) == 0 else grade_book[len(grade_book)-1]['STT'] + 1,
        "id": input_id,
        "name": input_name,
        "info": (input_math, input_eng)
    }
    grade_book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {input_id} vào hệ thống!");

def update_scores(grade_book):
    student_id = input("Nhập mã học sinh cần cập nhật: ")
    for student in grade_book:
        if student["id"] == student_id:
            math_score = float(input("Nhập điểm Tóan mới: "))
            english_score = float(input("Nhập điểm Anh mới: "))
            student["info"] = (math_score, english_score)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
            return
    print("Không tìm thấy học sinh!");

def delete_student(grade_book):
    student_id = input("Nhap ma hoc sinh can xoa: ")
    for student in grade_book:
        if student["id"] == student_id:
            grade_book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return
    print("Không tìm thấy học sinh!");

def main():
    while True:
        choice = input(''' 
        === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
        1. Xem bảng điểm học sinh
        2. Thêm hồ sơ học sinh mới
        3. Cập nhật điểm số
        4. Xóa hồ sơ học sinh
        5. Thoat chương trình
        ================================
        Chọn chức năng (1-5): ''')
        match choice:
            case '1':
                display_grades(grade_book)
            case '2':
                add_student(grade_book)
            case '3':
                update_scores(grade_book)
            case '4':
                delete_student(grade_book)
            case '5':
                print('Thoát chương trình')
                break
            case _:
                print( 'Lựa chọn không hợp lệ')

main()