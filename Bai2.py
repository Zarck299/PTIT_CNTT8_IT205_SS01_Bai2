#Phân tích:
#Lỗi nằm ở việc xử lý kiểu dữ liệu đầu vào, input(luôn trả về kiểu chuỗi str
#Code lại:
print("- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN -")
name_patient = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân: "))
print("- KIỂM TRA DỮ LIỆU LƯU TRỮ --")
print("Bệnh nhân : ", name_patient)
print("Cân nặng dã nhập : ",weight)
print("CẢNH BÁO Kiểu dữ liệu dang lưu là : " , type(weight))