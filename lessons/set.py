drinks = {"fanta", "coke", "sprite"}

print(drinks)

# To create empty set
emptySet = set()

print("mirinda" in drinks)
print("fanta" in drinks)

set1 = {1,2,4}
set2 = {4,2,5,6}

print(set1 | set2)
print(set1 & set2)
print(set2 - set1)
print(set1-set2)

diction = {"email": "abc", "age":13}
print(diction["email"])

ingredient = set(("flour", "sugar", "milk"))
print(ingredient)

# .add()  and .update()

drinks.add("mirinda")

print(drinks)

favourite = ["bigi-apple", "bigi-cola"]

drinks.update(favourite)

# drinks.add(favourite) // This does not allow addition of list to the set
print(drinks)

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))

pythonMethods = {"sort", "lower", "upper", "title"}
print(pythonMethods)

pythonMethods.add("strip")
print(pythonMethods)

additional = ["join", "reduce", "round"]
pythonMethods.update(additional)

print(pythonMethods)