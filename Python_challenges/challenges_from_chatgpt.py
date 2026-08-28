# 1. Create a new list containing only the even numbers, then multiply each one by 2.
numbers = [2, 5, 8, 11, 14, 17, 20]
even_numbers = [x*2 for x in numbers if x % 2 == 0]
print(even_numbers)

#  2. Create a new list where:
# Names are stripped of unnecessary spaces.
# Names are converted to title case.
# Only students with a score of 70 or higher are included. 

students = [
    {"name": "  JOHN", "score": 75},
    {"name": "mary  ", "score": 88},
    {"name": "  PETER ", "score": 62},
    {"name": "susan", "score": 95}
]


formated_student = [{"name": x["name"].strip().title(),"score":x["score"]} for x in students if x["score"] >= 70]
print(formated_student)


# 3. Write a function:
# that returns:

# 90–100 → "A"
# 80–89  → "B"
# 70–79  → "C"
# 60–69  → "D"
# Below 60 → "F"

def calculate_grade(score):
    if score < 0 or score > 100:
        return "Invalid score"
    elif score >89 and score <= 100:
        return "A"
    elif score >=80 and score <=89:
        return "B"
    elif score >=70 and score <=79:
        return "C"
    elif score >=60 and score <=69:
        return "D"
    else:
        return "F"


print(calculate_grade(20))
print(calculate_grade(0))
print(calculate_grade(60))
print(calculate_grade(90))
print(calculate_grade(74))


# 4. Use map() and a lambda function to produce:

# ["Alice", "Bob", "Charlie", "David"]

names = ["  alice", "BOB  ", "  charlie ", "DAVID"]

format_names = list(map(lambda x: x.strip().title(), names))
print(format_names)

# 5. Write:

# def get_temperature():

# that returns a random temperature between 20 and 40.

# Then generate 50 temperatures and create a list containing only temperatures 30 or higher
import random

def get_temperature():
    return random.randrange(20,40)

temp = [temp for _ in range(50) if (temp := get_temperature()) >= 30]
print(temp)

# 5.
list1 = [1, 2, 3]
list2 = list1  # [1, 2, 3]
list3 = list1.copy() # [1, 2, 3]

list2.append(4)  #[1, 2, 3, 4]
list3.append(5) # [1, 2, 3,5]

print(list1)
print(list2)
print(list3)


# 7. BankAccount
# class BankAccount:
#     def __init__(self, balance):
        

