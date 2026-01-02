def total_salary_expense(employees):
    total = 0
    for item in employees:
        total += item["salary"]
    
    return total

def average_salary_by_department(employees,department):
    total = 0
    count = 0
    for item in employees:
        if item["department"]==department:
            total += item["salary"]
            count += 1
    avg_total = total/count
    return avg_total

def highest_salary(employees):
    highest_sal = employees[0]
    for item in employees:

        if item["salary"] > highest_sal["salary"]:
            highest_sal = item

    return highest_sal

def group_employees_by_department(employees):
    group_dept = {}
    for item in employees:
        dept = item["department"]
        if dept not in group_dept:
            group_dept[dept] = []
        group_dept[dept].append(item["name"])

    return group_dept

def get_employees_with_salary_above(employees, amount):
    highest_salary = []
    for item in employees:
        if item["salary"] > amount:
            highest_salary.append(item["name"])

    return highest_salary

employees = [
    {"emp_id": 1, "name": "Anita", "department": "HR", "salary": 52000},
    {"emp_id": 2, "name": "Meena", "department": "IT", "salary": 75000},
    {"emp_id": 3, "name": "Rohit", "department": "IT", "salary": 68000},
    {"emp_id": 4, "name": "Karan", "department": "Finance", "salary": 45000},
    {"emp_id": 5, "name": "Sneha", "department": "HR", "salary": 58000},
]
print(total_salary_expense(employees))
print(average_salary_by_department(employees,"IT"))
print(highest_salary(employees))
print(group_employees_by_department(employees))
print(get_employees_with_salary_above(employees, 60000))