class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes sound")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} meows")


dog1 = Dog("Dog1")
dog2 = Dog("Dog2")
cat1 = Cat("Cat1")

for x in (dog1, dog2, cat1):
    x.speak()




class CreditCard:
    def pay(self, amount):
        print(f"Paid ₦{amount} using Credit Card")

class PayPal:
    def pay(self,amount):
        print(f"Paid ₦{amount} using PayPal")

class BankTransfer:
    def pay(self,amount):
        print(f"Paid ₦{amount} using Bank Transfer")

def checkout(payment, amount):
    payment.pay(amount)


checkout(CreditCard(), 5000)
# credit_card = CreditCard()
# paypal = PayPal()
# bank_transfer = BankTransfer()

# for payment in (credit_card, paypal, bank_transfer):
#     payment.pay(5000)