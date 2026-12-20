# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              "Salary:", round(self.calculate_salary(), 2))


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee(101, "Aman", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee(102, "Riya", "HR", 500, 40),
    Intern(103, "Karan", "IT", 10000, 0.9)
]

total = 0
print("--- MONTHLY PAYROLL REPORT ---")
for employee in employees:
    employee.display_info()
    total += employee.calculate_salary()

print("Total monthly expenditure:", round(total, 2))
