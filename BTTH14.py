grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]
def display_grades(book):
    print(f'''--- BẢNG ĐIỂM HỌC SINH ---
    {"Mã SV":<7}| {"Tên Học Sinh":<7}| {"Điểm Toán":<7}| {"Điểm Anh":<7}| ĐTB
-----------------------------------------------------------------------''')


def main():
    while True:
        choice = input('''=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5): ''')
        match choice:
            case "1":
                display_grades(grade_book)
            case "2":
                 
            case _:
                 







main()