# name and welcome message
name = input("Enter your name: ")
print("Welcome " + name, "to your Grade Tracker")

# variables
grades = []
 # DEBUGGING 001: Prompt user for number of grades to enter <------
num__grades = int(input("How many grades would you like to enter? "))
for i in range(num__grades):
    grade = int(input(f"Enter grade {i + 1}: "))
    grades.append(grade)

average = sum(grades) / len(grades) if grades else 0
letter_grade = ""
grades_entered = False

# Menu loop
while True:
    print("\n==============================")
    print("      GRADE TRACKER ")
    print("==============================")
    print("1. Enter new grades")
    print("2. View current grades")
    print("3. View average")
    print("4. View letter grade")
    print("5. View pass/fail status")
    print("6. Exit program")
    print("==============================")

    choice = input("Enter your choice: ")

    # Enter new grades
    if choice == "1":

        grade1 = int(input("Enter your first grade: "))
        grade2 = int(input("Enter your second grade: "))
        grade3 = int(input("Enter your third grade: "))

        # Grade validation
        while grade1 < 0 or grade1 > 100:
            print("Error: Grade 1 is out of range. Please enter a grade between 0 and 100.")
            grade1 = int(input("Enter your first grade: "))

        while grade2 < 0 or grade2 > 100:
            print("Error: Grade 2 is out of range. Please enter a grade between 0 and 100.")
            grade2 = int(input("Enter your second grade: "))

        while grade3 < 0 or grade3 > 100:
            print("Error: Grade 3 is out of range. Please enter a grade between 0 and 100.")
            grade3 = int(input("Enter your third grade: "))

        # Calculate average
        average = (grade1 + grade2 + grade3) / 3

        # Letter grade system
        if average >= 90:
            letter_grade = "A"
        elif average >= 80:
            letter_grade = "B"
        elif average >= 70:
            letter_grade = "C"
        elif average >= 60:
            letter_grade = "D"
        else:
            letter_grade = "F"

        grades_entered = True
        print("Your grades have been successfully recorded!")

    # Display current grades
    elif choice == "2":
        if grades_entered:
            print(f"Your first grade is: {grade1}")
            print(f"Your second grade is: {grade2}")
            print(f"Your third grade is: {grade3}")
        else:
            print("Please enter your grades first.")

    # Display average with two decimal places
    elif choice == "3":
        if grades_entered:
            print(f"Your average is: {average:.2f}%")
        else:
            print("Please enter your grades first.")

    # Display letter grade
    elif choice == "4":
        if grades_entered:
            print(f"Your letter grade is: {letter_grade}")
        else:
            print("Please enter your grades first.")

    # Pass or fail system
    elif choice == "5":
        if grades_entered:
            if average >= 70:
                print("Congratulations! You passed.")
            else:
                print("Sorry, you did not pass. Better luck next time.")
        else:
            print("Please enter your grades first.")

    # Exit program
    elif choice == "6":
        print(f"Thank you for using Grade Tracker, {name}!")
        break

    # Invalid menu selection
    else:
        print("Invalid choice. Please select a number between 1 and 6.")

    # BUG FIX 1: Pause before returning to menu
    input("\nPress Enter to return to the menu...")
