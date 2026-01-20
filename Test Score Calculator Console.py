#Input Validation
def valueInput():
    while True:
        try:
            value = int(input())
            if value > 0:
                return value
            else:
                print("Invalid Input. Please Try Again.")
        except ValueError:
            print("Invalid Input. Please Try Again.")

#Main Function
def main():
    #Input number of students
    numStudents = int(input("Enter number of students: "))

    #Input number of tests per student
    for student in range(1, numStudents + 1):
        print("Student", student)
        numTests = int(input("Enter number of tests: "))
        totalScore = 0

        #Input test scores
        for test in range(1, numTests + 1):
            score = int(input(f"Enter score for test {test}: "))
            totalScore += score

        #Calculate average test scores and prints results
        average = totalScore / numTests
        print(f"Average score for Student {student} is: {average}")

main()
