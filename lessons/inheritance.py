class Cup:
    def __init__(self, size):
        self.size = size
        self.is_clean = True

# Inheritance
class KidCup(Cup):
    pass

cup1 = KidCup("large")
cup1.size = "small"
print(cup1.size)

class SmallCup:
    def size(self):
        print("size small")

class PremiumCup(SmallCup):
    def size(self):
        super().size()
        print("size small, premium")



scup = SmallCup()
pcup = PremiumCup()

# scup.size()
pcup.size()


# using super
class StudentRecord:
    # def __init__(self):
    #     self.age = age

    def printName(self, name):
        print( f"{name} years old")

class Scores(StudentRecord):
    def printName(self, name):
        super().printName(name)
        return f"{name}"


student1 = Scores()
print(student1.printName('James'))