# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
# các key trong employee: employee_id, full_name, department, status

# Lấy mã nhân viên
# employee_id = employee[0]
# dict truy cập phần tử bằng key chứu không phải bằng index
employee_id = employee["employee_id"]


# Lấy họ tên nhân viên
# full_name = employee["name"]
# không có key name, phải đổi thành full_name
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
# employee["employee_status"] = "official"
# không có key employee_status, đổi thành status
employee["status"] = "official"

# Thêm lương cơ bản
# employee. append("base_salary", 15000000)
# trong dict không có append, muốn thêm mới thì tạo 1 key trong dict và gán giá trị cho key đó 
employee["base_salary"] = 15000000

# Xóa phòng ban
# del employee["team"]
# không có key team, đổi thành department
del employee["department"]

print("Mã nhân viên:", employee_id)
print ("Họ tên nhân viên:", full_name)
print ("Thông tin nhân viên sau xử lý:", employee)