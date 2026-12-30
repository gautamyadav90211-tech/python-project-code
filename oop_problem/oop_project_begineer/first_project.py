# # mini student management system
# class studentmanagement:
#     def __(self, name, age, marks, email, passed, student_id):
#         print("\n student detail")
#         self.name = ''
#         self.age = int()
#         self.marks = []
#         self.email = ''
#         self.passed = True
#         self.__student_id = student_id
#         self.dictonary = {}


#     def display(self):
#         print("name: ", self.name)
#         print("age: ", self.age)
#         print("marks: ", self.marks)
#         print("email: ", self.email)
#         print("passed: ", True)
#         print("student_id: ", self.__student_id)

#     def calculate_marks(self, total_marks):
#         total_marks = 0
#         for num in self.marks:
#             total_marks += num
#             print("total marks", total_marks)
#     def percentage(self, percentage):
#         total = 0
#         for num in self.marks:
#             total += num
#             print(total)
#             percentage = total / 5
#             print("percentage", percentage)

#     def check_result(self, percentage):
#         if percentage >= 150:
#             print("pass")
#         else:
#             print("fail")

#     def add_new_marks(self, new_marks):
#         self.marks.append(new_marks)
#         print(new_marks)

#     def get_student_id(self, student__id):
#         return student__id

#         self.dictonary = {
#             "name": self.name,
#             "age": self.marks,
#             "email": self.email,
#             "marks": self.marks,
#             "passed": self.passed,
#             "student_id": self.__student_id,
#         }


# Mini Student Management System


class StudentManagement:

    def __init__(self, name, age, marks, email, passed, student_id):

        self.name = name
        self.age = age
        self.marks = marks
        self.email = email
        self.passed = passed
        self.__student_id = student_id

        self.dictionary = {
            "name": self.name,
            "age": self.age,
            "marks": self.marks,
            "email": self.email,
            "passed": self.passed,
            "student_id": self.__student_id,
        }

    # Display student details
    def display(self):
        print("\n----- Student Details -----")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("Email:", self.email)
        print("Passed:", self.passed)
        print("Student ID:", self.__student_id)

    # Calculate total marks
    def calculate_total(self):
        total_marks = 0

        for num in self.marks:
            total_marks += num

        print("Total Marks:", total_marks)
        return total_marks

    # Calculate percentage
    def percentage(self):
        total = self.calculate_total()
        percentage = total / (len(self.marks) * 100) * 100

        print("Percentage:", percentage, "%")
        return percentage

    # Check result
    def check_result(self):
        percentage = self.percentage()

        if percentage >= 33:
            print("Result: Pass")
        else:
            print("Result: Fail")

    # Add new marks
    def add_new_marks(self, new_marks):
        self.marks.append(new_marks)
        self.dictionary["marks"] = self.marks
        print("New marks added:", new_marks)

    # Getter method
    def get_student_id(self):
        return self.__student_id


# Create objects

student1 = StudentManagement(
    "Gautam", 15, [80, 75, 90, 85, 70], "gautam@gmail.com", True, 101
)

student2 = StudentManagement(
    "Rahul", 16, [60, 65, 70, 75, 80], "rahul@gmail.com", True, 102
)

# Test methods

student1.display()
student1.calculate_total()
student1.percentage()
student1.check_result()

student1.add_new_marks(95)

print("Student ID:", student1.get_student_id())

print("\nStudent Dictionary:")
print(student1.dictionary)
