"""
- nguyên nhân nhập số nhưng kiểu dữ liệu dạng chuỗi là do mặc định khi input nếu khôgn ép kiểu thì kiểu dữ liệu sẽ ở dạng chuỗi vì vậy nên
khi nhập vào là số , về mặt trực quan cũng là số nhưng khi kiểm tra kiểu dữ liệu thì là str
"""

# code 
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = int(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : " , name_patient)
print("Cân nặng đã nhập : " , weight)

# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : " , type(weight))