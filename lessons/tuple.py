ingredient = "salt", "curry", "thyme", "maggi"
single_item = "pen",
print(type(single_item))
print(ingredient[2])

width, _,height = (3,4,3)
print(width, height, _)

core, *others = ingredient # using * saves the rest of the tupples in a list
print(others)
