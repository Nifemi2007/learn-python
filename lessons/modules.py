import platform
from greetings import time 

# print(greetings)

print(platform.system())
# print(dir(greetings))
print(time["seconds"])
print("modules.py")

import datetime
x = datetime.datetime.now()



print(f"Today is {x.strftime("%A")}, {x.day} {x.strftime("%B")}, {x.year}")

print(f"Today is {x.strftime("%A")}, {x.day} {x.strftime("%b")}, {x.year}")
print(x.year)
print(x.day)
print(x.strftime("%A"))
print(f"{x.strftime("%A")}, {x.day}/{x.month}/{x.year}")