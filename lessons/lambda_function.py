from functools import reduce

numbers = [1,3,4,3,4]
values = [(1, "e", "hey"), (4, "d", "man"), (2, "a", "ok")]

print(list(map(lambda x: x+1, numbers)))
print(list(filter(lambda x:x != 2,numbers)))
print(list(sorted(values, key= lambda x: x[1] + x[2])))
print(list(sorted(values, key = lambda x: x[0])))


max_number = reduce(lambda acc, x: acc if x < acc else x, numbers)
print(max_number)

sum_number = reduce(lambda acc, x: acc + x, numbers)
print(sum_number)

fancy_comp = { (lambda x: x*x)(x) for x in range(5)}
print(fancy_comp)


sum_number = reduce(lambda acc, x: acc + x, fancy_comp)

print(sum_number)

price = 3000

# tax is 5% of price

tax = lambda p: p * 0.05

print(type(tax))
print(tax(price))

# double_espresso_shots = lambda single_shots: single_shots * 2
# print(double_espresso_shots(2))

menu_prices = [4.50, 3.50, 5.00]

updated_prices = list(map(lambda price: price + 0.50, menu_prices))
print(updated_prices)

drinks = ["latte", "espresso", "mocha"]
loud_drinks = list(map(lambda d: d.upper(), drinks))
print(loud_drinks)

# Filter
menu_items = [
    {"name": "Espresso", "price": 3.50},
    {"name": "Latte", "price": 4.50},
    {"name": "Mocha", "price": 5.00}
]

filter_items = list(filter(lambda item: item["price"]  < 4.00, menu_items))
print(filter_items)

sorted_items = (sorted(menu_items, key=lambda item:item["price"]))
print(sorted_items)

cart = [
    {"item": "cup", "qty": 10},
    {"item": "spoon", "qty":3}
]

sorted_cart = sorted(cart, key = lambda item:item["qty"])
print(sorted_cart)

catalog =[
     {"name": "cup", "price": 10},
        {"name": "spoon", "price":3}
]
arrange= list(map(lambda x: {"name": x["name"], "price":x["price"] + 0.50}, catalog))
print(arrange, catalog)


# list

lowercase = ["ade", "bayo", "charles", "dayo", "esther"]

# list as map
uppercase = [x.upper() for x in lowercase]
capitalize = [x.title() for x in lowercase]
print(uppercase)
print(capitalize)

# list as filter
scores = [120, 30, 320, 90,49, 50,31, 45, 34]
below50 = [score for score in scores if score < 50]
above50 = [score for score in scores if score >= 50]
print(below50)
print(above50)

# list as reduce
acc = 0
score_sum = [acc := acc + score for score in scores][len(scores)-1]
print(score_sum)

# real reduce
score_sum = reduce(lambda acc, x: acc + x, scores)
print(score_sum)

# map. Map is faster than list
capitalize2 = list(map(lambda x:x.title(), lowercase))
print(capitalize2)


# list(map(lambda x: x * 2, prices)) using list
no = [43,55,24,23,23]
double_no = [n * 2 for n in no]
print(double_no)


# def add_one(x):
#     return x + 1

# # This is a lot of code for a temporary, one-time operation
prices = [3.0, 4.0]
# updated_prices = list(map(add_one, prices))

# updated_prices = [x + 1 for x in prices]
updated_prices = list(map(lambda x: x +1, prices))
print(updated_prices)

sugar_level = "Low"
get_pump_count = lambda level : 4 if sugar_level == "High" else 2

pumps_to_dispense = get_pump_count(sugar_level)
print(pumps_to_dispense)