# input kiểu dữ liệu str
# output kiểu dữ liệu 
# Mã bệnh nhân-str
# Nhiệt độ cơ thể-float
# Nhịp tim- int

# cách 1
temperature = float(input("Nhập nhiệt độ: "))
heart_rate = int(input("Nhập nhịp tim: "))

# cách 2
temperature = input("Nhập nhiệt độ: ")
heart_rate = input("Nhập nhịp tim: ")

temperature = float(temperature)
heart_rate = int(heart_rate)

# Số lượng biến cần dùng (bộ nhớ): Cách 1 ít hơn Cách 2
# Độ ngắn gọn: Cách 1 ngắn hơn
# Bộ nhớ sử dụng: Cách 1 tiết kiệm hơn
# Dễ đọc code: Cách 1 dễ đọc hơn
# Dễ debug: Cách 1 khó debung hơn

# Dựa trên so sánh ta chọn cách 1
print("HỆ THỐNG TIẾP NHẬN SINH HIỆU")
patient_id = input("Nhập mã bệnh nhân: ")
temperature = float(input("Nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập nhịp tim: "))

print("\nKẾT QUẢ CHUẨN HÓA DỮ LIỆU")

print("Mã bệnh nhân:", patient_id)

print("Nhiệt độ cơ thể:", temperature, "độ C")
# print("→ Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))

print("Nhịp tim:", heart_rate, "nhịp/phút")
# print("→ Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))

