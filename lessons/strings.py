food = "  Rice, beans, brEAd  "
newFood =[]

updatedFood = food.split(", ")
for f in updatedFood:
    newFood.append(f.strip().title())

print(", ".join(newFood))

name = "Alice"
drink = "latte"
price = 4.50

receipt = "Order for " + name + ": " + drink + " - ₦" + str(price)
print(receipt)
receipt = f"Order for {name}: {drink} — ₦{price:.2f}"
print(receipt)


raw_order_list = "latte,espresso,mocha"
menu_display = ""
# 1. Split the comma-separated string into a List
items = raw_order_list.split(",")

# 2. Join the List using a newline character (\n) as the separator
menu_display = "\n".join(items)

print(menu_display)

sentence = "latte and espresso"
words = sentence.split(" and ")
print(words)
rejoined = "-".join(words)
print(rejoined)

print(drink[0:3])


text = "espresso with milk and caramel with and chocolate"
# .split(seperator, maxsplit). Maxsplit defines the maximum number of split that should be made
fText = text.split("with", 1)
print(fText)