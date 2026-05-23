'''
1. Phân tích Input / Output
-- Input
Dữ liệu	            Kiểu dữ liệu
menu_choice	        int	       
branch_count	    int	
class_count	        int	
student_count	    int	


--Output

Hệ thống hiển thị:

Menu chức năng
Tổng số học viên từng chi nhánh
Chi nhánh có số học viên cao nhất
Danh sách lớp dưới 10 học viên
Thông báo nếu không có lớp nào dưới 10 học viên
Hướng dẫn sử dụng
Thông báo lỗi nhập liệu
Thông báo thoát chương trình



'''
#Đề xuất giải pháp

'''
Sử dụng vòng lặp
while True

Dùng để:

Hiển thị menu liên tục
Bắt người dùng nhập lại khi sai
for

Dùng để:

Duyệt từng chi nhánh
Duyệt từng lớp học

'''
#Thiết kế thuật toán (Pseudocode)
'''
Lặp vô hạn:
    Hiển thị menu

    Nhập lựa chọn menu

    Nếu chọn 1:
        Nhập số chi nhánh

        Với mỗi chi nhánh:
            Nhập số lớp

            total_students = 0

            Với mỗi lớp:
                Nhập số học viên

                Nếu âm:
                    nhập lại

                cộng vào total_students

                nếu dưới 10:
                    lưu lớp vào danh sách

            In tổng học viên chi nhánh

            Kiểm tra chi nhánh lớn nhất

        In chi nhánh lớn nhất

        Nếu có lớp dưới 10:
            in danh sách
        Ngược lại:
            in thông báo không có

    Nếu chọn 2:
        In hướng dẫn sử dụng

    Nếu chọn 3:
        In "Thoát chương trình"
        Kết thúc

    Ngược lại:
        Báo lỗi menu

'''

while True:
    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    try:
        menu_choice = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("Vui lòng nhập số nguyên!")
        continue

    if menu_choice == 1:

        while True:
            try:
                branch_count = int(input("Nhập số lượng chi nhánh: "))

                if branch_count <= 0:
                    print("Số chi nhánh phải lớn hơn 0!")
                    continue

                break

            except ValueError:
                print("Vui lòng nhập số nguyên!")

        max_students = 0
        max_branch = 0
        has_low_class = False

        for branch_index in range(1, branch_count + 1):

            print(f"\n--- Chi nhánh {branch_index} ---")

            while True:
                try:
                    class_count = int(input("Nhập số lớp học: "))

                    if class_count <= 0:
                        print("Số lớp phải lớn hơn 0!")
                        continue

                    break

                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            total_students = 0

            for class_index in range(1, class_count + 1):

                while True:
                    try:
                        student_count = int(
                            input(f"Nhập số học viên lớp {class_index}: ")
                        )

                        if student_count < 0:
                            print("Số học viên không được âm!")
                            continue

                        break

                    except ValueError:
                        print("Vui lòng nhập số nguyên!")

                total_students += student_count

                if student_count < 10:
                    has_low_class = True
                    print(
                        f"Lớp dưới 10 học viên: "
                        f"Chi nhánh {branch_index} - Lớp {class_index}"
                    )

            print(f"Tổng học viên chi nhánh {branch_index}: {total_students}")

            if total_students > max_students:
                max_students = total_students
                max_branch = branch_index

        print("\n========== BÁO CÁO ==========")

        print(
            f"Chi nhánh có nhiều học viên nhất: "
            f"Chi nhánh {max_branch} "
            f"({max_students} học viên)"
        )

        if has_low_class == False:
            print("Không có lớp nào dưới 10 học viên.")

    elif menu_choice == 2:

        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
        print("1. Chọn chức năng từ menu.")
        print("2. Nhập số lượng chi nhánh.")
        print("3. Nhập số lớp của từng chi nhánh.")
        print("4. Nhập số học viên từng lớp.")
        print("5. Hệ thống sẽ thống kê tự động.")
        print("6. Số học viên không được âm.")

    elif menu_choice == 3:

        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 3.")