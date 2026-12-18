
# Project: Collection Manipulator
# Student Data Organizer

students = []

print("===================================")
print("   Welcome to Student Data Organizer")
print("===================================")

while True:

    print("\nSelect an option:")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Information")
    print("4. Delete Student")
    print("5. Display Subjects Offered")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":

        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        age = int(input("Enter Student Age: "))
        grade = input("Enter Student Grade: ")
        dob = input("Enter Date of Birth : ")

        subjects = input("Enter Subjects : ")

        subject_list = subjects.split(",")
        subject_set = set(subject_list)

        student_tuple = (student_id, dob)

        student = {
            "name": name.title(),
            "age": age,
            "grade": grade.upper(),
            "subjects": list(subject_set),
            "details": student_tuple
        }

        students.append(student)

        print("\nStudent added successfully!")

    # Display All Students
    elif choice == "2":

        print("\n--- Display All Students ---")

        if len(students) == 0:
            print("No student records found.")

        else:
            for student in students:

                student_id = student["details"][0]
                dob = student["details"][1]

                print("\nStudent ID:", student_id)
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Grade:", student["grade"])
                print("Date of Birth:", dob)
                print("Subjects:", ", ".join(student["subjects"]))

           
    # Update Student
    elif choice == "3":

        student_id = int(input("Enter Student ID to update: "))

        found = False

        for student in students:

            if student["details"][0] == student_id:

                print("1. Update Age")
                print("2. Update Grade")
                print("3. Update Subjects")

                update_choice = input("Enter your choice: ")

                if update_choice == "1":
                    student["age"] = int(input("Enter New Age: "))
                    print("Age updated successfully!")

                elif update_choice == "2":
                    student["grade"] = input("Enter New Grade: ").upper()
                    print("Grade updated successfully!")

                elif update_choice == "3":
                    subjects = input("Enter New Subjects: ")
                    subject_list = subjects.split(",")
                    student["subjects"] = list(set(subject_list))
                    print("Subjects updated successfully!")

                else:
                    print("Invalid update choice.")

                found = True
                break

        if found == False:
            print("Student not found.")

   

       # Delete Student
    elif choice == "4":

        student_id = int(input("Enter Student ID to delete: "))

        found = False

        for student in students:

            if student["details"][0] == student_id:

                students.remove(student)
                found = True

                print("Student deleted successfully!")
                break

        if found == False:
            print("Student not found.")

    # Display Subjects Offered
    elif choice == "5":

        all_subjects = set()

        for student in students:

            for subject in student["subjects"]:
                all_subjects.add(subject.strip().title())

        print("\n--- Subjects Offered ---")

        if len(all_subjects) == 0:
            print("No subjects available.")

        else:
            for subject in all_subjects:
                print(subject)

    # Exit
    elif choice == "6":

        print("\nThank you for using Student Data Organizer!")
        print("Program Exited Successfully.")
        break

    else:
        print("Invalid choice! Please select from 1 to 6.")
