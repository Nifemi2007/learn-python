# to write in a file
with open("test.txt", "w") as file:
    file.write("Testing...\n")


# to edit a file
with open("test.txt", "a") as file:
    file.write("Adding a new line")


# to read a file content
with open("test.txt", "r") as file:
    content = file.read()
    
print(content)