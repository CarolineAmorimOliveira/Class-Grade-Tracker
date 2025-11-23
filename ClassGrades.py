classGrades = {} # initialize dictionary

numberOfClassesTaken = int(input("How many classes did you take last semester? "))

# input loop
for i in range(numberOfClassesTaken):
    className = input("Enter a class name: ")
    grade = input("What grade did you get in " + className + "? ")
    classGrades[className] = grade

print("Here are your grades from the previous semester:")

# output loop
for key in classGrades:
    print("In", key, "you got a", classGrades[key])