class CupName:
    def __init__(self):
        self.content = ""

    def __str__(self):
        return f"{self.content}"

    def __repr__(self):
        return f"CupName({self.content}) = {self.content}"

   

cup1 = CupName()
cup1.content = "Fanta"

print(repr(cup1))
print(cup1)



class ChoiceFood:
    def __init__(self, food, drink):
        self.food = food
        self.drink = drink


# Use for addition
    # def __add__(self, drink):
    #     return self.food + " and " + drink

# Defines the informal representation of a string
    # def __str__(self):
    #     return f"{self.food} and {self.drink}"

# __repr__, defines the formal representation of a string and often used for debugging
    def __repr__(self):
        return f"ChoiceFood({self.food}, {self.drink})"
order1 = ChoiceFood("Bread", "Coke")
print(repr(order1))

# order2 = ChoiceFood("Rice", "Sprite")
# print(order1 + "fanta" )


class Cup:
    def __init__(self):
        print("cup manufactured")

cup1 = Cup()
# print(cup1)


class TestCup:
    def __init__(self):
        self.material = "paper"

cup_instance = TestCup()
print(cup_instance.material)






class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    def display(self):
        print(f"{self.name} is {self.age} years old")


person1 = Details("Jane", 13)
person1.display()
