student_score = {
    "name": "Taiye",
    "age": 13,
    "class": "Jss 2"
}

print(student_score)

student_score["class"] = "Jss 1"
student_score["score"] = 90
print(student_score)


# updating a key

student_score.pop("name")
print(student_score)
# To prevent KeyError
getRecord = student_score.get("address")
print(getRecord)

# OR
if "name" in student_score.keys():
    print(student_score["name"])

print(len(student_score))