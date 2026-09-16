# TXT FILES
# to write in a file
with open("test.txt", "w") as file:
    file.write("Testing...\n")


# to edit a file
with open("test.txt", "a") as file:
    file.write("Adding a new line")


# to read a file content
with open("test.txt", "r") as file:
    content = file.read()
    
# print(content)

# CSV FILES
import csv

# newline ="" tells python to allow csv handles newline character

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "Class"])
    writer.writerow(["Mike", 20, "400lv"])
    writer.writerow(["Patrick", 19, "300lv"])

with open("data.csv", "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)


# JSON FILES
import json

record = {"name": "Tade", "age": 13, "status": True,}
# indent is used for formatting the file

with open("record.json", "w") as file:
    json.dump(record, file, indent=4)

with open("record.json", "r") as file:
    content = json.load(file)
    print(content)