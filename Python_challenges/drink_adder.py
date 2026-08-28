drink_list = ["fanta", "coke", "sprite", "tea"]


customer_choice = input("Which drink do you want? delete or add: ")
# print(customer_choice)

def add_choice(choice):
    if choice not in drink_list:
        drink_list.append(choice)
        print(f"Drink added to choice: {drink_list}")
    elif choice in drink_list:
        print("Drink already in record")

def delete_choice(choice):
    if choice in drink_list:
        drink_list.remove(choice)
        print(f"Drink deleted: {drink_list}")
    else:
        print("Drink not in record")


if customer_choice == "delete":
    choice_drink = input("Enter the name of drink to delete: ")
    confirm = input("Are you sure you want to delete? Yes/no: ")
    if confirm.lower() == 'yes':
       delete_choice(choice_drink)
    else:
        print(f"The current record is {drink_list}")

else:
    choice_drink = input("Enter the drink to add: ")
    add_choice(choice_drink)


    

