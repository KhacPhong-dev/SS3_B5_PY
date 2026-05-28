print("=== KIOSK HR ===")

while True:

    employee_id = input("ID: ")
    employee_name = input("Name: ")
    department = input("Department: ")
    while True:
        salary = float(input("Salary (>0): "))
        if salary > 0:
            break
        print("Lỗi! Nhập lại.")
    while True:
        kpi_score = float(input("KPI (1.0-5.0): "))
        if 1.0 <= kpi_score <= 5.0:
            break
        print("Lỗi! Nhập lại.")
    while True:
        experience_years = int(input("Experience (>=0): "))
        if experience_years >= 0:
            break
        print("Lỗi! Nhập lại.")
    print("\n--- E-PROFILE ---")
    print("- ID:", employee_id)
    print("- Name:", employee_name)
    print("- Salary:",salary, "VND")
    print("- KPI Score:", kpi_score, "/ 5.0")
    print("- Experience:", experience_years, "years")
    print("\n--- SYSTEM LOG ---")
    print("employee_id        |", type(employee_id))
    print("employee_name      |", type(employee_name))
    print("current_salary     |", type(salary))
    print("performance_score  |", type(kpi_score))
    print("experience_years   |", type(experience_years))

    choice = input("\nTiếp tục? (y/n): ")
    if choice == "n":
        print("Tạm biệt!")
        break
#luồng
# Chào màn hình
# Nhập thông tin
# while kiểm tra dữ liệu
# In hồ sơ + log
# Hỏi tiếp tục? (y/n)
# n → thoát