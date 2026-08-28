# 1.
def document_saver(record):
    length = len(record)
    # print(len(record))
    with open("students.txt", "w") as file:
        file.write("")

    for i in range(length):
        with open("students.txt", "a") as file:
            file.write(", ".join(record[i]) + '\n')

            

students = [
    ["John","85","72","90"],
    ["Mary","67","81","75"],
    ["David","90","88","95"],
    ["James","abc","70","80"],
    ["Sarah","78","65"],
    ["Peter","92","84","89"]
]

document_saver(students)
