# *args -- save arguments in tuples
# **kwargs -- save arguments in key:value pairs
def arguments(*args):
    result = 1
    for a in args:
        result *= int(a)
    print(result)


arguments(2,3,5,34,5,3,2,2)

def usingKwargs(**kwargs):
    for k, v in kwargs.items():
        print(f"Name: {k}, Age: {v}")

usingKwargs(Alice=40, Bola=23)
usingKwargs(James=8, Jane=9)

# def mix_ingredients(liquid, powder):
#     print("Mixing ", liquid ," with ", powder)

# mix_ingredients("milk", "cocoa")