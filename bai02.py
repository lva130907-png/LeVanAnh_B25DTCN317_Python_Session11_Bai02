""" 
    - Dictionary employee gồm các key: employee_id, full_name, department, status.
    - employee_id = employee[0] lỗi vì dictionary truy cập bằng key, không phải index.
    - Dictionary không truy cập phần tử bằng index như list.
    - Lấy mã nhân viên: employee["employee_id"].
    - full_name = employee["name"] lỗi vì không tồn tại key "name".
    - Key đúng để lấy họ tên là: "full_name".
    - employee["employee_status"] = "official" chưa cập nhật đúng vì key "employee_status" không tồn tại, nó sẽ tạo key mới.
    - Muốn cập nhật trạng thái phải dùng key: "status".
    - employee.append("base_salary", 15000000) lỗi vì dictionary không có phương thức append().

 """

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee.setdefault("base_salary", 15000000)

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý: \n", employee)