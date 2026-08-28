class Student:

    def __init__(self, name, matricNo, scores):
        self.name = name
        self.matricNo = matricNo
        self.scores = scores
        self.total = 0
        self.average = 0
        self.grade = ""
        self.status = ""
        self.threshold = False
        self.result = []

    def total_score(self):
        # self.total = reduce(lambda acc, x: acc + x, self.scores.values())
        self.total = sum(self.scores.values())
        # print(self.total)
        return self.total


    def calc_average(self):
        self.total_score()
        self.average = self.total / len(self.scores)
        
        # print("total aver: ",self.total )
        return self.average

    def calc_grade(self):
        if self.average > 100 or self.average <0:
            self.grade = "Invalid grade"
        elif self.average >= 70 and self.average < 101:
            self.grade = "A"
        elif self.average >=60 and self.average < 70:
            self.grade = "B"
        elif self.average >=50 and self.average < 60:
            self.grade = "C"
        elif self.average >= 45 and self.average < 50:
            self.grade = "D"
        elif self.average >= 40 and self.average < 45:
            self.grade = "E"
        else:
            self.grade = "F"

        return self.grade

        # print(self.grade)

    # def check_score_threshold(self):
    #     for i in self.scores.values():
    #         if i < 40:
    #             self.threshold = False
    #             break
    #         else:
    #             self.threshold = True
    #     return self.threshold

    def calc_status(self):
        # if self.average >= 40 and self.check_score_threshold() == True:
        #     self.status = "PASS"
        # else:
        #     self.status = "FAIL"

        check = all(score >= 40 for score in self.scores.values())

        if self.average >= 40 and  check:
            self.status = "PASS"
        else:
            self.status = "FAIL"

        return self.status
        # print(self.status)

    def show_result(self):
        self.total_score()
        self.calc_average()
        self.calc_grade()
        self.calc_status()

        print("---------------------------------")
        print(f"Name: {self.name}\nMatric Number: {self.matricNo}\n\n")
        for i in self.scores.items():
            print(f"{i[0]}: {i[1]}")
        print("\n")
        print(f"Total: {self.total}\nAverage: {self.average}\nGrade: {self.grade}\nStatus: {self.status}")
        print("---------------------------------\n")



student1 = Student( "John",
    "ENG2026001",
    {
        "Mathematics": 75,
        "Physics": 68,
        "Programming": 2,
        "Electronics": 100,
        "English": 6
    })

student2 = Student( "Kemi",
    "ENG2026002",
    {
        "Mathematics": 70,
        "Physics": 68,
        "Programming": 84,
        "Electronics": 60,
        "English": 68
    })

student3 = Student( "Bayo",
    "ENG2026003",
    {
        "Mathematics": 50,
        "Physics": 68,
        "Programming": 64,
        "Electronics": 60,
        "English": 60
    })


student1.show_result()
student2.show_result()
# print("average",student3.calc_average())
# print("total",student3.total_score())
student3.show_result()

# def analyze_students(students):



# Next task scale it up
# 🔥 Now move to the next part

# You've completed the individual Student object part.

# Your next task is the part you commented out:

# # def analyze_students(students):

# Create:

# students = [student1, student2, student3]

# Then write:

# def analyze_students(students):
#     # your code

# It should:

# Find the student with the highest average
# Find the student with the lowest average
# Calculate the class average
# Count the number of students who passed
# Count the number of students who failed
# Display students whose average is greater than 70
# Important restriction

# For this part, don't use NumPy or pandas.

# Try using:

# lists
# for loops
# functions
# your Student methods
# max()
# min()
# sum()
# len()
# if

# This next part will test whether you can work with multiple objects, which is a much more important OOP skill than creating one object.

# def add(a, b):
#     return a + b
# assert add(2, 3) == 5