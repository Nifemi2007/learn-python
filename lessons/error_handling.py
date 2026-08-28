# try:
#     result = 10/0
# except ZeroDivisionError:
#     print("You can't divide by zero")

# try:
#     # value = int("a34") #ValueError
#     value = int("w" + 3) #TypeError
# except ValueError:
#     print("ValueError: Invalid input")
# except TypeError:
#     print("TypeError: Invalid input")


def divide(x,y):
    try:
        result = x/y
    except ZeroDivisionError:
        print("Invalid number for y")
    finally:
        print("The result is:",round(result,3))
        

divide(20,7)