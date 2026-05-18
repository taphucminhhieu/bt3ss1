# Họ và tên bệnh nhân
# Mã bệnh án (Định dạng nội bộ, ví dụ: BN1024, BA9901...)
# Khoa/Phòng khám chỉ định (Ví dụ: Khoa Nội, Phòng Khám Mắt, Răng Hàm Mặt...)


# phân tích kiểu dữ liệu : 
# name_user dữ liệu là string để lưu trữ văn bản 
# id_user dữ liệu là string để có thể lưu trữ cả các văn bản và số 
# department dữ liệu là string vì chỉ có văn bản



name_user = input("Nhập tên bệnh nhân: ")
id_user = input("Mã bệnh án: ")
department = input("Khoa: ")

print(f"Bệnh nhân: {name_user} -Mã BA: {id_user} -Chuyển tới: {department}")




