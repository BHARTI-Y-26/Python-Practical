## Name: Bharti Yadav
# Roll Number: 10381
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary: Rs.", round(self.calculate_salary(), 2))


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate,
                 hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend,
                 attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee(101, "Amit", "Computer Science",
                     30000, 8000, 5000, 3000),

    PartTimeEmployee(102, "Neha", "Mathematics",
                     500, 40),

    Intern(103, "Rahul", "IT", 12000, 0.90)
]


print("===== UNIVERSITY PAYROLL REPORT =====")

total_expenditure = 0

for employee in employees:
    employee.display_info()
    total_expenditure += employee.calculate_salary()

print("\nTotal Monthly Payroll Expenditure: Rs.",
      round(total_expenditure, 2))