class University:

    def __init__(self):
        self.database = {}

    # Main menu
    def menu(self):

        while True:
            first_input = input("""
========== UNIVERSITY ADMISSION SYSTEM ==========

1. Student Information
2. Age Validation
3. Marks Validation
4. Allow for Admission
5. Exit

Enter your choice: """)

            if first_input == "1":
                self.information()

            elif first_input == "2":
                self.check_age_validation()

            elif first_input == "3":
                self.check_marks()

            elif first_input == "4":
                self.allow_for_admission()

            elif first_input == "5":
                print("Thank you! Exiting...")
                break

            else:
                print("Invalid choice! Try again.")

    # Store student information
    def information(self):

        self.name = input("Enter your name: ")

        self.age = int(input("Enter your age: "))

        self.class_ = input("Enter your class: ")

        self.student_id = input("Enter your ID: ")

        self.marks = float(input("Enter your marks: "))

        self.database = {
            "name": self.name,
            "age": self.age,
            "class": self.class_,
            "id": self.student_id,
            "marks": self.marks,
        }

        print("\nStudent information stored successfully!")

        print(self.database)

    # Age validation
    def check_age_validation(self):

        if not self.database:
            print("Please enter student information first.")
            return

        if self.age >= 18:
            print("Age validation successful.")
            print("Student is eligible by age.")

        else:
            print("Student is not eligible by age.")

    # Marks validation
    def check_marks(self):

        if not self.database:
            print("Please enter student information first.")
            return

        if self.marks >= 60:
            print("Marks validation successful.")
            print("Student is eligible by marks.")

        else:
            print("Student is not eligible by marks.")

    # Final admission validation
    def allow_for_admission(self):

        if not self.database:
            print("Please enter student information first.")
            return

        if self.age >= 18 and self.marks >= 60:

            print("\n========== ADMISSION SUCCESSFUL ==========")

            print("Name:", self.name)
            print("Age:", self.age)
            print("Class:", self.class_)
            print("ID:", self.student_id)
            print("Marks:", self.marks)

            print("Congratulations! You are eligible for admission.")

        else:
            print("Sorry! You are not eligible for admission.")


# Create object
university = University()

# Start program
university.menu()
