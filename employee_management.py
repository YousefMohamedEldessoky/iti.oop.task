class Employee:
    def __init__(self, employee_id, name, age):
        self.employee_id = employee_id
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Employee ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

    def calculate_salary(self):
        return 0


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, age, monthly_salary):
        super().__init__(employee_id, name, age)
        self.monthly_salary = monthly_salary

    def display_info(self):
        super().display_info()
        print("Type: Full-Time")
        print(f"Monthly Salary: {self.monthly_salary}")

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, age, hourly_rate, hours_worked):
        super().__init__(employee_id, name, age)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def display_info(self):
        super().display_info()
        print("Type: Part-Time")
        print(f"Hourly Rate: {self.hourly_rate}")
        print(f"Hours Worked: {self.hours_worked}")

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Freelancer(Employee):
    def __init__(self, employee_id, name, age, project_rate, projects_completed):
        super().__init__(employee_id, name, age)
        self.project_rate = project_rate
        self.projects_completed = projects_completed

    def display_info(self):
        super().display_info()
        print("Type: Freelancer")
        print(f"Project Rate: {self.project_rate}")
        print(f"Projects Completed: {self.projects_completed}")

    def calculate_salary(self):
        return self.project_rate * self.projects_completed


employees = [
    FullTimeEmployee(101, "Ahmed", 30, 12000),
    PartTimeEmployee(102, "Sara", 22, 100, 120),
    Freelancer(103, "Omar", 27, 2500, 6),
    FullTimeEmployee(104, "Mona", 35, 15000),
    PartTimeEmployee(105, "Ali", 24, 80, 100)
]

total_payroll = 0
highest_salary = 0
highest_paid_employee = None

print(" Employees ")

for employee in employees:
    employee.display_info()
    salary = employee.calculate_salary()
    print(f"Salary: {salary}")
    print("-" * 30)

    total_payroll += salary

    if salary > highest_salary:
        highest_salary = salary
        highest_paid_employee = employee

print("\n Employee Report ")
print(f"Total Employees: {len(employees)}")
print(f"Total Payroll: {total_payroll}")
print(f"Highest Salary: {highest_salary}")
print(f"Employee with Highest Salary: {highest_paid_employee.name}")
print(f"Employee ID: {highest_paid_employee.employee_id}")