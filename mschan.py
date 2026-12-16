# Parent class
class Employee:
    def init(self, name, salary, employee_Id):
        self.name = name
        self.salary = salary
        self.employee_Id = employee_Id

    def display(self):
        print("Employee ID:", self.employee_Id)
        print("Employee name:", self.name)
        print("Employee Salary: $", self.salary)
# Child class
class Manager(Employee):
    def init(self, name, salary, employee_Id, department, bonus):
        super().init(name, salary, employee_Id)
        self.department = department
        self.bonus = bonus

    def display_manager(self):
        self.display()
        print("Department:", self.department)
        print("Bonus: $", self.bonus)

    def calculate_total_salary(self):
        total = self.salary + self.bonus
        print("Total salary: $", total)
# Child class
class Staff(Employee):
    def init(self, name, salary, employee_Id, position, allowance):
        super().init(name, salary, employee_Id)
        self.position = position
        self.allowance = allowance

    def display_staff(self):
        self.display()
        print("Position:", self.position)
        print("Allowance: $", self.allowance)
        print("Total salary: $", self.salary + self.allowance)

# Create objects
m1 = Manager("Kim", 100000, "K01", "IT Manager", 50000)
s1 = Staff("Nak", 100, "K02", "Service Crew", 50)

print("______ Manager Details ______ ")
m1.display_manager()
m1.calculate_total_salary()

print("______ Staff Details ______ ")
s1.display_staff()