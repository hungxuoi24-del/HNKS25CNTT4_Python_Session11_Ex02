employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn A",
    "department": "Python Backend",
    "status": "probation" 
}

# Mã nhân viên
employee_id = employee['employee_id']

# Họ tên nhân viên
employee_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương 
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print(f"Mã nhân viên: {employee_id}")
print(f"Họ tên nhân viên: {employee_name}")
print(f"Thông tin nhân viên sau xử lý: {employee}")