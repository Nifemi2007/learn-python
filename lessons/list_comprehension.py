new_set = {" cinnamon ", "cocoa ", "cinnamon"} 

format_set = {x.strip().title() for  x in new_set}
print(format_set)


details = [
    {"name": "KaTe","age": 13},
    {"name": "TAde ", "age":12},
    {"name": " KennY", "age":10}
]


format_details = [x["name"].strip().title() for x in details]
filter_details = [x for x in details if x["age"] > 10]
print(filter_details)
# format_details = list(map(lambda x: x["name"].strip().title(), details))
print(format_details)

menu = {"Latte": 4.50, "Espresso": 3.50, "Mocha": 5.00}

menu2 = {drink: price-0.5 for drink, price in menu.items()}

print(menu2)

stock = {"cups": 100, "lids": 150}

new_stock = {price: p *2 for price, p in stock.items()}
print(new_stock)

print(stock.keys())

sizes = ["large", "small", "medium", "large"]
format_sizes = ["Premium" if x == "large" else "Regular" for x in sizes]
print(format_sizes)

squares = [x *x for x in range(10)]
print(squares)

import random
def get_weather_data():
    return random.randrange(90, 110)


result = [temp for _ in range(20) if (temp := get_weather_data()) >= 100]
print(result)


list1 = [2,5,4]
list2 = list1.copy()
print(list2)