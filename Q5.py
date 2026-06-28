def student_database():
    students = {}

    while True:
        print("1. Add Student")
        print("2. Search Student")
        print("3. Display All Students")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                roll = int(input("Enter Roll Number: "))
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                city = input("Enter City: ")

                students.update({
                    roll: {
                        "Name": name,
                        "Age": age,
                        "City": city
                    }
                })

                print("Student added successfully!")

            elif choice == 2:
                roll = int(input("Enter Roll Number to Search: "))
                student = students.get(roll)

                if student:
                    print("\nStudent Details:")
                    print("Name:", student["Name"])
                    print("Age:", student["Age"])
                    print("City:", student["City"])
                else:
                    print("Student not found.")

            elif choice == 3:
                if students:
                    print("\nAll Student Records:")
                    for roll, details in students.items():
                        print(f"\nRoll No: {roll}")
                        print("Name:", details["Name"])
                        print("Age:", details["Age"])
                        print("City:", details["City"])
                else:
                    print("No student records available.")

            elif choice == 4:
                print("Thank you for using the Student Database!")
                break

            else:
                print("Invalid choice! Please select between 1 and 4.")

        except ValueError:
            print("Invalid input! Please enter numeric values where required.")

student_database()