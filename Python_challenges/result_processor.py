def calc_grade(average):
        if average > 100 or average <0:
            grade = "Invalid grade"
        elif average >= 70 and average < 101:
            grade = "A"
        elif average >=60 and average < 70:
            grade = "B"
        elif average >=50 and average < 60:
            grade = "C"
        elif average >= 45 and average < 50:
            grade = "D"
        elif average >= 40 and average < 45:
            grade = "E"
        else:
            grade = "F"

        return grade

def process_students():
    with open("students.txt", "r") as file:
        content = file.read()

    split_content = content.split("\n")
    
    for each in split_content:
        each_arr = each.split(", ")
        name, *scores = each_arr
        total, average = 0,0.0
        for i in range(len(scores)):
            try:
                total += int(scores[i])
                
            except ValueError:
                print(f"Invalid score for {name}: \"{scores[i]}\". Skipping...")
                break
            
        average = round(total / len(scores), 2)
        grade = calc_grade(average)
        # print(name, scores)

        print(name, total, average, grade)
    
process_students()