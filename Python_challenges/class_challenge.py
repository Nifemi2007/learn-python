# 1. 
class Student:
    def __init__(self, name,age,course):
        self.name = name
        self.age = age
        self.course = course

    def __str__(self):
        return f"{self.name } {self.age} {self.course}"

student1 = Student("John", 20, "Python")
student2 = Student("Sarah", 22, "JavaScript")

print(student1)
print(student2)

# 2. 
class Car:
    def __init__(self, brand, model, year ):
        self.brand = brand
        self.model = model
        self.year= year

    def display_info(self):
        print(f"{self.brand} {self.model} {self.year}")

car1 = Car("Toyota", "Corolla", 2022)
car2 = Car("Honda", "Civic", 2024)

car2.display_info()
car1.display_info()