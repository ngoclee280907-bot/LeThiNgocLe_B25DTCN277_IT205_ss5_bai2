# PHÂN TÍCH LỖI:
# total_students đặt ngoài vòng lặp nên bị cộng dồn
# CN1 30 + 25 + 28 = 83 đúng
# CN2 83 + 20 + 22 + 18 = 143 sai vì cộng luôn CN1
# CN3 143 + 35 + 32 + 30 = 240 sai vì cộng luôn CN1, CN2

# SỬA LỖI

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    total_students = 0

    for classroom in range(1, class_count + 1):

        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: ")
        )

        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")