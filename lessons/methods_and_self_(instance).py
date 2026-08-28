# class Cup:
#     def greet(self):
#         print(self)
#         print("Ready for coffee")

# cup1 = Cup()
# print(cup1)
# print(cup1.greet())

class Arithmetic:
    def __init__(self, number):
       self.amount = number


    def add(self,other):
       self.amount = self.amount + other
       print(f"{self.amount}")

    def subtract(self, other):
       self.amount = self.amount - other
       print(f"{self.amount}")


num1 = Arithmetic(10)
num1.add(2)
num1.subtract(5)
num1.add(10)


class BankBalance():
    def __init__(self, amount):
        self.amount = amount

    def __str__(self):
        return (f"Balance: {self.amount}")

    def deposit(self, other):
        self.amount += other
        return self.amount

    def withdraw(self, other):
        if self.amount >= other:
            self.amount -= other
        else:
            self.amount = "Insufficient balance"

bank1 = BankBalance(1000)
bank1.deposit(1000)
bank1.withdraw(4000)
print(bank1)


# class method
class ModifyString:
    result = ""
    def __init__(self, value):
        self.value = value
        self.output = 0

   
    @classmethod
    def addS(cls, word):
        cls.result = word + "s"
        return cls.result

    @staticmethod
    def addTwoNumbers(x,y):
        return x + y

    def multipy(self, x,y):
        self.output = x* y
        return self.output
        

word1 = ModifyString(20)
print(word1.addS("bag")) # for class method, require "cls"
print(ModifyString.addTwoNumbers(3,5)) # for static method does not require "self" or "cls"
print(word1.multipy(3,4)) # for instance method, require "self"
       
