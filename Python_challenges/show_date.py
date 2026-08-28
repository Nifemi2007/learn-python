import datetime
print("Date shower")


user_input = input("What do you want to know? month, year or day: ")
date = datetime.datetime.now()

if user_input == "month":
    print(f"{date.strftime("%B")}")
elif user_input == "day":
    print(f"{date.strftime("%A")}, {date.day}")
elif user_input == "year":
    print(date.year)
else:
    print("Invalid input")

# print(date.strftime("%A"))