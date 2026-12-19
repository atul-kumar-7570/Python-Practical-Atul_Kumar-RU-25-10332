# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<7}{self.name:<16}{self.department:<14}{self.__class__.__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)


def main():
    staff = [
        FullTimeEmployee("E001", "Dr. Sharma", "Computer Sci", 60000, 20, 10, 8000),
        FullTimeEmployee("E002", "Prof. Verma", "Mathematics", 55000, 20, 10, 5000),
        PartTimeEmployee("P101", "Neha Singh", "Physics", 500, 80),
        PartTimeEmployee("P102", "Rahul Jain", "Computer Sci", 650, 60),
        Intern("I201", "Aman Gupta", "Computer Sci", 12000, 90),
        Intern("I202", "Pooja Rao", "Library", 10000, 75),
    ]

    print("=" * 66)
    print("              MONTHLY PAYROLL REPORT")
    print("=" * 66)
    print(f"{'ID':<7}{'Name':<16}{'Dept':<14}{'Type':<18}{'Salary':>11}")
    print("-" * 66)
    total = 0
    for emp in staff:  # polymorphic call
        sal = emp.calculate_salary()
        total += sal
        print(emp.display_info() + f"{sal:>11,.2f}")
    print("-" * 66)
    print(f"{'TOTAL EXPENDITURE':<55}{total:>11,.2f}")
    print("=" * 66)


if __name__ == "__main__":
    main()
