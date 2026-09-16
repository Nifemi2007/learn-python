class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary  = salary

    def display_info(self):
        print(f"Name: {self.name}\nSalary: {self.salary}")

# class Manager(Employee):
#     def __init__(self,name, salary, department):
#         # super().__init__
#         self.name  = name
#         self.salary = salary
#         self.department = department

#     def display_department(self):
#         self.display_info()
#         print(f"Department: {self.department}")

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display_department(self):
        self.display_info()
        print(f"Department: {self.department}")



employee = Employee("John", 50000)
manager = Manager("Sarah", 80000, "IT")

employee.display_info()
manager.display_department()