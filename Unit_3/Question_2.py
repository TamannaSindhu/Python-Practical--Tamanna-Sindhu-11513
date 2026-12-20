# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 3
# Question No: 3

# Base Class
class Employee:

    def _init_(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):

    def _init_(self, emp_id, name, department,
                 base_salary, hra, da, bonus):

        super()._init_(emp_id, name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        super().display_info()
        print("Employee Type: Full Time")


# Part Time Employee
class PartTimeEmployee(Employee):

    def _init_(self, emp_id, name, department,
                 hourly_rate, hours_worked):

        super()._init_(emp_id, name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print("Employee Type: Part Time")


# Intern Class
class Intern(Employee):

    def _init_(self, emp_id, name, department,
                 stipend, attendance_factor):

        super()._init_(emp_id, name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

    def display_info(self):
        super().display_info()
        print("Employee Type: Intern")


# Store mixed employee objects in a list
employees = []

# Create employees
e1 = FullTimeEmployee(
    101, "Rahul", "IT", 30000, 5000, 3000, 2000
)

e2 = PartTimeEmployee(
    102, "Priya", "HR", 300, 80
)

e3 = Intern(
    103, "Amit", "AI", 10000, 0.90
)

employees.append(e1)
employees.append(e2)
employees.append(e3)


# Generate Payroll Report
print("\n========== MONTHLY PAYROLL REPORT ==========")

total_expenditure = 0

for emp in employees:

    print("\n--------------------------------")
    emp.display_info()

    salary = emp.calculate_salary()

    print("Monthly Salary: Rs.", round(salary, 2))

    total_expenditure += salary


print("\n================================")
print("Total Employees:", len(employees))
print("Total Monthly Expenditure: Rs.",
      round(total_expenditure, 2))
print("================================")
