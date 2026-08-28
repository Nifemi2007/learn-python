recycle = True
while recycle:
    item = input("Which waste do you want to dispose? ")

    if item in ["Plastics", "plastic films", "glass bottles", "drink cartons", "cans"]:
        print(f"Dispose {item} in blue bin")
    elif item in ["Paper", "cardboard", "books","cardboard packaging"]:
        print(f"Dispose {item} in green bin")
    elif item in ["Food waste", "plate scrapings", "mouldy food", "pet food", "tea bags","coffee grounds"]:
        print(f"Dispose {item} in grey bin")
    elif item in ["Garden waste including grass clippings", "leaves", "dead flowers/plants" ,"windfall fruit"]:
        print(f"Dispose {item} in brown bin")
    elif item in ["crisp packets", "used nappies", "polystyrene"]:
        print(f"Dispose {item} in black bin")
    else:
        print("Use the red bin")

    response = input("To recycle again enter y to stop enter n: ")
    if response == "y":
        recycle = True
    else:
        recycle = False

