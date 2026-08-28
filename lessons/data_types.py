x, y = input("Enter two numbers: ").split(",")
# x, y = input("Enter two numbers: ").split("")


# Validity check before conversion
def checkDigit(input):
    if input.isdigit():
        count = int(input)
        print("Conversion successful")
    else:
        print("Invalid user input")
        count = 0



checkDigit(x)
checkDigit(y)



# Using try/except to display error
inp = "9"

try:
    print(int(inp))
except ValueError:
    print("Invalid number")

