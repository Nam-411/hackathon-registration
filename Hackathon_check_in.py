# Name: Nam Pham
# Period: AM
# Hackathon Registration

workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()

option = ""

while option != "10":
    print("========== HACKATHON CHECK-IN ==========")
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")
    print("")
    option = input("Enter your choice: ")

    if option == "1":
        number = 1
        for workshops in registrations.values():
            print(f"{number}. {workshops}")
            number += 1
        print()

    elif option == "2":
        name = input("Enter a student name: ")
        new_name = name.strip(" ")
        final_name = new_name.lower()
        if final_name in registrations:
            print(f"Workshop: {registrations[final_name]}")
        else:
            print("Student not found.")

    elif option == "3":
        name = input("Enter the student's name: ")
        new_name = name.strip(" ")
        final_name = new_name.lower()
        if final_name not in registrations:
            print("Student not found")
        elif final_name in checked_in:
            print("This student is already checked in")
        else:
            checked_in.add(final_name)
            print(f"{final_name} has been checked in.")

    elif option == "4":
        registered = len(registrations)
        checked = len(checked_in)
        registered_set = set(registrations.keys())
        missing_students = registered_set - set(checked_in)
        print("========== ATTENDANCE REPORT ==========")
        print("")
        print(f"Registered students: {registered}")
        print(f"Checked in: {checked}")
        print(f"Still waiting for: {len(missing_students)}")
        print("")
        if not missing_students:
            print("Everyone is checked in!")
        else:
            for student in sorted(missing_students):
                print(f"- {student}")

    elif option == "5":
        if checked_in:
            removed_student = checked_in.pop()
            print(f"Removed check-in for {removed_student}.")
        else:
            print("There are no check-ins to remove.")

    elif option == "6":
        reset_1 = input("Would you like to clear all attendance?: ")
        if reset_1.lower().strip() == "no":
            print("Reset cancelled.")
        else:
            reset_2 = input("Are you fully sure?: ")
            if reset_2.lower().strip() == "no":
                print("Reset cancelled.")
            else:
                checked_in.clear()
                print("Attendance has been cleared.")

    elif option == "7":
        new_student = input("Enter a student name: ").lower().strip()
        if new_student in registrations:
            print("This student is already registered.")
        else:
            number = 1
            for workshop in workshops:
                print(f"{number}. {workshop}")
                number += 1
            add_workshop = int(input("Enter workshop number: "))
            add_workshop -= 1
            registrations[new_student] = workshops[int(add_workshop)]
            print(f"{new_student} is registered for {workshops[int(add_workshop)]}")

    elif option == "8":
        check_student = input("Enter a student's name: ").lower()
        check_student = check_student.strip()
        if check_student in registrations:
            print(f"Workshop: {registrations[check_student]}")
            number = 1
            for workshop in workshops:
                print(f"{number}. {workshop}")
                number += 1
            new_workshop = int(input("Enter a new workshop number for the student: "))
            new_workshop -= 1
            registrations[check_student] = workshops[int(new_workshop)]
        else:
            print("Student not found.")

    elif option == "9":
            number = 1
            for workshop in workshops:
                print(f"{number}. {workshop}")
                number += 1
            choice = int(input("Enter a workshop number: ")) - 1
            workshop_choice = workshops[choice]
            registered_students = set()
            for student, workshop in registrations.items():
                if workshop == workshop_choice:
                    registered_students.add(student)
            regist_and_checked = (registered_students & checked_in)
            print(f"========== {workshop_choice} Check-Ins ==========")
            print("")
            if regist_and_checked:
                print(f"Checked in: {len(regist_and_checked)}")
                for student in sorted(regist_and_checked):
                    print(f"- {student}")
            else:
                print("No registered students have checked in for this workshop yet.")

    elif option == "10":
        print("Goodbye!")

    else:
        print("Invalid option!")

"""
0. Tuples are great for the workshop names since if you have no intention of changing them
then this is the best option as sets can't be changed. However a list could also work if
you do plan on the user of the code changing whatever values are inside.
1. In the dictionary a new line appears with the inputted name and workshop as index 5.
But an existing student's workshop just simply changes to that new one and that's it.
2. Set difference and intersections are essentially yin and yang, diff finds out which values
or variables aren't present in both sets, while inter finds those that are present in both.
3. .pop() returns the student removed from checked_in and puts them back to registration and
it checks if the set is empty first to make sure whether or not to remove anything at all.
4. After .clear() it only clears the checked_in set, not affecting the registration dictionary
at all.

"""