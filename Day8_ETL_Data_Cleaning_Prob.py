def parse_record(line):
        
        column = line.strip().split(",")
        col = [c.strip() for c in column]

        id = col[0]
        name = col[1] if col[1]!="" else None
        department = col[2] if col[2]!="" else None
        salary = col[3]

        try:
            emp_id = int(id)
        except ValueError:
            emp_id = None

        try:
            salary = float(salary)
        except ValueError:
            salary = None

        # if department == "":
        #     department = None

        # if name == "":
        #     name = None
                
        return {
                "emp_id" : emp_id,
                "name" : name,
                "department" : department,
                "salary" : salary
                }

def build_employee_list(lines):
     
     cleaned = []

     for line in lines:
          if not line.strip():
               continue
          emp = parse_record(line)
          cleaned.append(emp)

     return cleaned
     
def count_invalid_salary(cleaned_data):
     
    count = 0
    for emp in cleaned_data:
        if emp["salary"]==None:
            count += 1

    return count

# Method 1
def average_salary_by_department1(cleaned_data):
     
    avg_sal = {}
    count = {}
    for emp in cleaned_data:
        if emp["salary"] is not None and emp["department"] is not None:
            dept = emp["department"]
            sal = emp["salary"]

            if dept not in avg_sal:
                avg_sal[dept] = 0
            avg_sal[dept] += sal

            if dept not in count:
                count[dept] = 0
            count[dept] += 1
            
    avg_dept_sal = {}
    for dept in avg_sal:
        avg_salary = avg_sal[dept]/count[dept]  
        avg_dept_sal[dept] = round(avg_salary,2)

    return avg_dept_sal

# Method 2
def average_salary_by_department2(cleaned_data):

    total = {}
    count = {}

    for emp in cleaned_data:
        if emp["salary"] is not None and emp["department"] is not None:
            dept = emp["department"]
            sal = emp["salary"]

            total[dept] = total.get(dept,0) + sal
            count[dept] = count.get(dept,0) + 1

            result = {t:round(total[t]/count[t],2) for t in total}

    return result

def find_incomplete_records(cleaned_data):

    mylist = []
    for emp in cleaned_data:
        if emp["emp_id"] is None or emp["name"] is None or emp["department"] is None or emp["salary"] is None:
            mylist.append(emp)

    return mylist


raw_data = [
    "101, Anita , HR , 52000 ",
    "102, Meena,IT,75000",
    "103  , Rohit , IT , 68000",
    "ABC, Karan , Finance , 45000",
    "105, Sneha,,58000",
    "106, ,HR,60000",
    "107, Ravi,IT,INVALID",
]
for lines in raw_data:
    record = parse_record(lines)
    print("parsed data :",record)
clean_list = build_employee_list(raw_data)
print("build_employee_list :",clean_list)
count = count_invalid_salary(clean_list)
print("count_invalid_salary :",count)
print(average_salary_by_department1(clean_list))
print(average_salary_by_department2(clean_list))
print("incomplete records :",find_incomplete_records(clean_list))