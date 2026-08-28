# 1.
numbers = [4, 7, 2, 9, 4, 7, 10, 12, 2, 15]

filtered = [x for x in numbers if x > 5 and x%2 == 0]
print(filtered)

# 2.
student = ("John", 21, "Computer Engineering", 85)
name, age, department, score = student[0], student[1], student[2], student[3]
print(f"{name} is {age} years old\nDepartment: {department}\nScore: {score}")


#3. 
numbers = [1, 2, 3, 2, 4, 1, 5, 3, 6]
unique = list(set(numbers))
print(unique)

# 4.
student = {
    "name": "David",
    "age": 22,
    "department": "Computer Engineering",
    "score": 78
}

print(f"{student["name"]}\nDepartment: {student["department"]}\n\n")
student["score"] = 85
student["level"] = 300

for i in student:
    print(f"{i.title()}: {student[i]}")

# Prints the student's name.
# Prints the department.
# Changes the score to 85.
# Adds "level": 300.
# Prints the entire dictionary.

# 5. 
students = [
    {"name": "John", "score": 75},
    {"name": "Mary", "score": 88},
    {"name": "David", "score": 62},
    {"name": "Sarah", "score": 91},
]

pass_record = [x for x in students if x["score"] >=70]
print(pass_record)

# 6. 
students = [
    ("John", "Math"),
    ("Mary", "Physics"),
    ("David", "Math"),
    ("Sarah", "Computer Science"),
    ("Peter", "Physics"),
]

subjects = [x[1] for x in students]
unique_subjects = list(set(subjects))
print(unique_subjects)

numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6]
numbers = tuple(numbers)
print(numbers)
numbers = set(numbers)
print(numbers)