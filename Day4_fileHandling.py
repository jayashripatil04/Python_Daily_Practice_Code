import csv

def read_csv_safe(file_path):
    try:
        with open(file_path,'r') as file:
            data = file.readlines()
        return data
    except FileNotFoundError:
        print("file not found",file_path)
        return []
    
def parse_employee_line(line):
    
    column = line.strip().split(",")

    emp_id_str = column[0]
    name = column[1]
    department = column[2]
    salary_str = column[3]

    emp_id = int(emp_id_str)
    try:
        salary = float(salary_str)
    except ValueError:
        salary = None

    return {
        "emp_id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }

def build_employee_list(lines):
    
    employees = []
    if not lines:
        return employees
    
    for line in lines[1:]:
        if not line.strip():
            continue
        emp = parse_employee_line(line)
        employees.append(emp)

    return employees

def safe_average_salary(employees):

    total = 0
    count = 0
    for emp in employees:
        if emp["salary"] is not None:
            total += emp["salary"]
            count += 1
    
    if count == 0:
        return "No valid salary data"
    return round(total / count, 2)

def count_invalid_salary(employees):

    count = 0
    for emp in employees:
        if emp["salary"] is None:
            count += 1

    return count

file = "C:/Users/GOKUL/Desktop/Code/Python/employees.csv"
lines = read_csv_safe(file)
employees = build_employee_list(lines)
print("parsed employees:")
for e in employees:
    print("***",e)
avg = safe_average_salary(build_employee_list(lines))
print("average salary:",avg)
invalid_salary_count = count_invalid_salary(build_employee_list(lines))
print("invalid_salary_count :",invalid_salary_count)