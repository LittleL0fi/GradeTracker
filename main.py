# Grade Tracker v0.3.2

name = input("Enter your name: ")
print("Welcome " + name, "to your Grade Tracker")

# Variables
grades = []
average = 0
letter_grade = ""

# Main menu loop
while True:

    print("\n==============================")
    print("      GRADE TRACKER v0.3.2")
    print("==============================")
    print("1. Enter new grades")
    print("2. View current grades")
    print("3. View average")
    print("4. View letter grade")
    print("5. View pass/fail status")
    print("6. View highest grade")
    print("7. View lowest grade")
    print("8. Add a grade")
    print("9. Delete a grade")
    print("10. Edit a grade")
    print("11. View grade statistics")
    print("12. Reset grades")
    print("13. Exit program")
    print("==============================")

    choice = input("Enter your choice: ")

    # Calculate average
    if len(grades) > 0:

        average = sum(grades) / len(grades)

        # Calculate letter grade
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

    else:
        average = 0
        letter_grade = ""

    # Enter new grades
    if choice == "1":

        try:
            amount = int(input("How many grades? "))

            if amount <= 0:
                print("Please enter a positive number.")

            else:

                # Clear previous grades
                grades.clear()

                for i in range(amount):

                    while True:

                        try:
                            grade = int(input(f"Enter grade {i + 1}: "))

                            if 0 <= grade <= 100:
                                grades.append(grade)
                                break

                            else:
                                print("Grade must be between 0 and 100.")

                        except ValueError:
                            print("Please enter a number.")

                print("Your grades have been successfully recorded!")

        except ValueError:
            print("Please enter a valid number.")

    # View current grades
    elif choice == "2":

        if len(grades) > 0:

            number = 1

            for grade in grades:
                print(f"Grade {number}: {grade}%")
                number += 1

        else:
            print("Please enter your grades first.")

    # View average
    elif choice == "3":

        if len(grades) > 0:
            print(f"Your average is: {average:.2f}%")

        else:
            print("Please enter your grades first.")

    # View letter grade
    elif choice == "4":

        if len(grades) > 0:
            print(f"Your letter grade is: {letter_grade}")

        else:
            print("Please enter your grades first.")

    # View pass/fail status
    elif choice == "5":

        if len(grades) > 0:

            if average >= 70:
                print("Congratulations! You passed!")

            else:
                print("Unfortunately, you failed.")

        else:
            print("Please enter your grades first.")

    # View highest grade
    elif choice == "6":

        if len(grades) > 0:

            highest = max(grades)

            print(f"Your highest grade is: {highest}%")

        else:
            print("Please enter your grades first.")

    # View lowest grade
    elif choice == "7":

        if len(grades) > 0:

            lowest = min(grades)

            print(f"Your lowest grade is: {lowest}%")

        else:
            print("Please enter your grades first.")

    # Add an individual grade
    elif choice == "8":

        try:
            grade = int(input("Enter your new grade: "))

            if 0 <= grade <= 100:

                grades.append(grade)

                print("Grade successfully added!")

            else:
                print("Grade must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

    # Delete a grade
    elif choice == "9":

        if len(grades) > 0:

            number = 1

            for grade in grades:
                print(f"Grade {number}: {grade}%")
                number += 1

            try:
                delete = int(input("Which grade do you want to delete? "))

                if 1 <= delete <= len(grades):

                    grades.pop(delete - 1)

                    print("Grade successfully deleted!")

                else:
                    print("That grade does not exist.")

            except ValueError:
                print("Please enter a valid number.")

        else:
            print("You have no grades to delete.")

    # Edit a grade
    elif choice == "10":

        if len(grades) > 0:

            number = 1

            for grade in grades:
                print(f"Grade {number}: {grade}%")
                number += 1

            try:
                edit = int(input("Which grade do you want to edit? "))

                if 1 <= edit <= len(grades):

                    new_grade = int(input("Enter your updated grade: "))

                    if 0 <= new_grade <= 100:

                        grades[edit - 1] = new_grade

                        print("Grade successfully updated!")

                    else:
                        print("Grade must be between 0 and 100.")

                else:
                    print("That grade does not exist.")

            except ValueError:
                print("Please enter a valid number.")

        else:
            print("You have no grades to edit.")

    # View grade statistics
    elif choice == "11":

        if len(grades) > 0:

            print("\n==============================")
            print("       GRADE STATISTICS")
            print("==============================")
            print(f"Student: {name}")
            print(f"Total grades: {len(grades)}")
            print(f"Highest grade: {max(grades)}%")
            print(f"Lowest grade: {min(grades)}%")
            print(f"Average: {average:.2f}%")
            print(f"Letter grade: {letter_grade}")

            if average >= 70:
                print("Status: Passing")

            else:
                print("Status: Failing")

            print("==============================")

        else:
            print("Please enter your grades first.")

    # Reset all grades
    elif choice == "12":

        confirm = input("Delete all grades? (yes/no): ")

        if confirm.lower() == "yes":

            grades.clear()

            print("All grades have been deleted.")

        else:
            print("Reset cancelled.")

    # Exit program
    elif choice == "13":

        print(f"Thank you for using Grade Tracker, {name}!")

        break

    # Invalid menu choice
    else:
        print("Invalid choice. Please try again.")

    # BUG FIX 001
    # Prevent menu from immediately displaying again
    input("\nPress Enter to return to the menu...")
