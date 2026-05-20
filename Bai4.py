# Phân tích Input / Output

# Input:
# age -> tuổi bệnh nhân (kiểu int)
# blood_pressure -> huyết áp tâm thu (kiểu int)
# blood_sugar -> đường huyết (kiểu int)

# Điều kiện:
# age < 75
# 90 <= blood_pressure <= 140
# blood_sugar < 150
# Không được nhập số âm
# Output:
# "Dữ liệu nhập vào không hợp lệ"
# "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# "TỪ CHỐI PHẪU THUẬT"
# Giải pháp 1: Flat Logic
# Gộp tất cả điều kiện vào một if lớn
# Ví dụ:
# if age < 0 or blood_pressure < 0 or blood_sugar < 0:
#     print("Dữ liệu nhập vào không hợp lệ")
#
# elif age < 75 and 90 <= blood_pressure <= 140 and blood_sugar < 150:
#     print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
#
# else:
#     print("TỪ CHỐI PHẪU THUẬT")
# Ưu điểm:
# - Code ngắn
# - Ít thụt lề
# Nhược điểm:
# - Điều kiện dài
# - Khó đọc nếu thêm nhiều tiêu chí
# - Khó biết bệnh nhân sai ở đâu
# Giải pháp 2: Nested If
# Kiểm tra từng bước một
# Ví dụ:
# if age < 0 or blood_pressure < 0 or blood_sugar < 0:
#     print("Dữ liệu nhập vào không hợp lệ")
#
# else:
#     if age < 75:
#         if 90 <= blood_pressure <= 140:
#             if blood_sugar < 150:
#                 print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
#             else:
#                 print("TỪ CHỐI PHẪU THUẬT")
#         else:
#             print("TỪ CHỐI PHẪU THUẬT")
#     else:
#         print("TỪ CHỐI PHẪU THUẬT")
# Ưu điểm:
# - Dễ đọc logic
# - Dễ sửa
# - Dễ thêm điều kiện mới
# Nhược điểm:
# - Code dài hơn
# - Nhiều thụt lề
# So sánh
# Flat Logic:
# - Ngắn gọn
# - Code gọn hơn
# - Khó mở rộng

# Nested If:
# - Dài hơn
# - Rõ ràng hơn
# - Dễ bảo trì hơn
# Chọn giải pháp
# Chọn Flat Logic
# Vì:
#  Do dữ liệu nhập vào ít và có điều kiện rõ ràng 
#  Và dễ quản lý hơn
# Trade-off:
# - Dễ sửa

age = int(input("Nhập tuổi: "))
systolic_blood = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập lượng đường huyết: "))
if age < 0 or systolic_blood < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào ko hợp lệ")
elif age < 75 and (systolic_blood >=90 and systolic_blood <=140) and blood_sugar < 150:
    print("Đủ điều kiện phẫu thuật")
else:
    print("Ko đủ điều kiện phẫu thuật")