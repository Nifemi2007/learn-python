total_sales = 0.0

def record_sale(amount):
    global total_sales # global keyword is used to reference the global variable
    total_sales = total_sales + amount
    print(f"Sale recorded: ₦{amount:.2f}")

record_sale(4.50)

count = 0
def increment():
    global count
    count = count + 1
    print(count)

increment()
increment()

def outer():
    x = "original"
    def inner():
        nonlocal x
        x = "modified"
    inner()
    print(x)

outer()

# print(kemi) This return NameError because variable isn't defined in any of the scope (LEGB)