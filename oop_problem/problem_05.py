# # # inherritance question doing all
# # # 1 how to create child class from parent class and access parent method
# # # ans :
# # class Parent:
# #     def __init__(self, name):
# #         self.name = name

# #     def display(self):
# #         print("Name:", self.name)


# # class Child(Parent):
# #     def display_child(self):
# #         print("Child class method")


# # s1 = Parent("Gautam")
# # s2 = Child("Naman")

# # # Parent method accessed through child object
# # s2.display()

# # # Child method
# # s2.display_child()


# # method overriding
# # class Parent:
# #     def display(self):
# #         print("I am parent class")


# # class Child(Parent):
# #     def display(self):
# #         print("I am child class")


# # s1 = Parent()
# # s2 = Child()

# # s1.display()
# # s2.display()


# # how to call parent class constructor in child class
# # class Parent:
# #     def __init__(self, name):
# #         self.name = name

# #     def display(self):
# #         print("Name:", self.name)


# # class Child(Parent):
# #     def __init__(self, name, age):
# #         super().__init__(name)  # Call parent constructor
# #         self.age = age

# #     def display_child(self):
# #         print("Name:", self.name)
# #         print("Age:", self.age)


# # s1 = Child("Gautam", 16)

# # s1.display()
# # s1.display_child()


# # how to access non private attribute from parent class in child class
# # class Parent:
# #     def __init__(self, name, age, work):
# #         print("Inside the parent")
# #         self.name = name
# #         self.age = age
# #         self.work = work

# #     def show(self):
# #         print("Name:", self.name)
# #         print("Age:", self.age)


# # class Child(Parent):
# #     def check(self):
# #         print("Name:", self.name)
# #         print("Age:", self.age)
# #         print("Work:", self.work)


# # s1 = Child("Gautam", 16, "Student")

# # s1.show()
# # s1.check()


# # # # private
# # # class parent:
# #     def __init__(self, name, age, work):
# #         print("inside the parent")
# #         self.__name = name
# #         self.__age = age
# #         self.work = work
# #     def show(self):
# #         print(self.__name)
# #         print(self.__age)

# # class child(parent):
# #     def check(self):
# #         print(self.__name)
# #         print(self.__age)


# # s1 = child("gautam", 16, "adult now")
# # s1.show()


# # how to access no private method from parent class
# class parent:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def add_balance(self, balance):
#         self.balance = balance


# class child(parent):
#     def display(self):
#         print("name: ", self.name)
#         print("age: ", self.age)
#         print("balance: ", self.balance)


# s1 = child("gautam", 16)
# s1.add_balance(8000)
# s1.display()


# # use of super method in inheritance


# class Parent:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# class Child(Parent):
#     def __init__(self, name, age):
#         super().__init__(name, age)

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# a1 = Child("Gautam", 16)
# a1.display()


# # how to inherit multiple attribute and method
# # my code according to this question


# # class Parent:
# #     def __init__(self, name, age):
# #         self.name = name
# #         self.age = age

# #     def add_roll(self, roll):
# #         self.roll = roll

# #     def add_gender(self, gender):
# #         self.gender = gender

# #     def display(self):
# #         print("Name:", self.name)
# #         print("Age:", self.age)
# #         print("Roll:", self.roll)
# # print("Gender:", self.gender)


# # class Child(Parent):
# #     def show(self):
# #         print("Student Details")
# #         self.display()


# # a1 = Child("Gautam", 16)

# # a1.add_roll(89)
# # a1.add_gender("Male")

# # a1.show()


# # class Child(Parent):
# #   def show(self):
# #      print("Student Details")
# #     self.display()


# # a1 = Child("Gautam", 16)

# # a1.add_roll(89)
# # a1.add_gender("Male")

# # a1.show()


# # # how to prevent method overriding in class
# # class parent:
# #     def __init__(self, name):
# #         self.name = name

# #     def add_gender(self, gender):
# #         self.gender = gender

# #     def display(self):
# #         print("name: ", self.name)
# #         print("gender: ", self.gender)


# # class child(parent):
# #     def show(self):
# #         print("student detail")
# #         self.display()


# # s1 = child("gautam")
# # s1.add_gender("male")
# # s1.display()
# # # method overidindg prevent
# # from typing import final


# # class Parent:
# #     @final
# #     def display(self):
# #         print("Parent display")


# # class Child(Parent):
# #     def display(self):
# #         print("Child display")


# # aggression in oop
# # what is aggression in oop ? .. Aggregation is a relationship between two classes where one class uses an object of another class.
# # how to create aggression between collage and student
# # class Student:
# #     def __init__(self, name, roll, age):
# #         self.name = name
# #         self.roll = roll
# #         self.age = age

# #     def display_student(self):
# #         print("Student:", self.name)
# #         print("Roll:", self.roll)
# #         print("Age:", self.age)


# # class College:
# #     def __init__(self, college_name, student):
# #         self.college_name = college_name
# #         self.student = student  # Aggregation

# #     def display_college(self):
# #         print("College:", self.college_name)
# #         self.student.display_student()


# # # Create student independently
# # s1 = Student("Gautam", 101, 16)

# # # Pass student object into college
# # c1 = College("NIT", s1)

# # c1.display_college()


# # # how to access object of another class inside class
# # # aggression topic
# # def new_func():
# #     class Address:
# #         def __init__(self, city, state):
# #             self.city = city
# #             self.state = state

# #         def display_address(self):
# #             print("City:", self.city)
# #             print("State:", self.state)


# #     class Student:
# #         def __init__(self, name, address):
# #             self.name = name
# #             self.address = address

# #         def display_student(self):
# #             print("Name:", self.name)

# #         # Accessing another class's method
# #             self.address.display_address()

# #         # Accessing another class's attributes
# #             print(self.address.city)
# #             print(self.address.state)


# # # Creating Address object independently
# #     a1 = Address("Gurgaon", "Haryana")

# # # Passing Address object into Student
# #     s1 = Student("Gautam", a1)

# #     s1.display_student()

# # new_func()


# # how to add multiple student in collage class
# class College:
#     def __init__(self, student):
#         self.students = [student]

#     def add_student(self, new_student):
#         self.students.append(new_student)

#     def display(self):
#         print("Students:", self.students)


# s1 = College("Gautam")

# s1.add_student("Niraj")
# s1.add_student("Hiya")

# s1.display()


# # create class a and b and inheric both in c
# class A:
#     def __init__(self, name, roll):
#         self.name = name
#         self.roll = roll

#     def display(self):
#         print("Name:", self.name)
#         print("Roll:", self.roll)


# class B:
#     def __init__(self, bank_name):
#         self.bank_name = bank_name

#     def display(self):
#         print("Bank name:", self.bank_name)


# class C(A, B):
#     def __init__(self, name, roll, bank_name):
#         A.__init__(self, name, roll)
#         B.__init__(self, bank_name)

#     def show(self):
#         print("Student details:")
#         A.display(self)

#         print("Bank details:")
#         B.display(self)


# s1 = C("Gautam", 89, "SBI")
# s1.show()


# how to use super in multiple interience
class A:
    def __init__(self, name, sec):
        self.name = name
        self.sec = sec


class B(A):
    def __init__(self, name, sec, gender, age):
        super().__init__(name, sec)

        self.gender = gender
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Section:", self.sec)
        print("Gender:", self.gender)
        print("Age:", self.age)


s1 = B("Gautam", "A", "Male", 16)
s1.display()

# how we resolve method name conflict in multiple interience


class A:
    def display(self):
        print("Display from A")


class B:
    def display(self):
        print("Display from B")


class C(A, B):
    pass


s1 = C()
s1.display()


# how to inheret parent fromchild and add new method in clid class
class Parent:
    def __init__(self, name):
        self.name = name


class Child(Parent):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

    def add_balance(self, balance):
        self.balance = balance

    def display(self):
        print("Name:", self.name)
        print("Roll:", self.roll)
        print("Balance:", self.balance)


s1 = Child("Gautam", 89)
s1.add_balance(5000)
s1.display()


# how to call both parent constructor in multiple inheritance
# class A:
#     def __init__(self, name, roll):
#         self.name = name
#         self.roll = roll


# class B:
#     def __init__(self, gender, age):
#         self.gender = gender
#         self.age = age


# class C(A, B):
#     def __init__(self, name, roll, gender, age):
#         A.__init__(self, name, roll)
#         B.__init__(self, gender, age)

#     def display(self):
#         print("Name:", self.name)
#         print("Roll:", self.roll)
#         print("Gender:", self.gender)
#         print("Age:", self.age)


# s1 = C("Gautam", 89, "Male", 16)
# s1.display()


# how to use instance in multiple inheritance
class A:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)


class B:
    def __init__(self, roll):
        self.roll = roll

    def show_roll(self):
        print("Roll:", self.roll)


class C(A, B):
    def __init__(self, name, roll):
        A.__init__(self, name)
        B.__init__(self, roll)


# Creating an instance of C
s1 = C("Gautam", 89)

# Accessing parent methods through child instance
s1.show_name()
s1.show_roll()


# how to inherit from class and use another clASS as a mixin
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Mixin class
class LoggingMixin:
    def log(self):
        print("Student information accessed")


# Inherit normal class and Mixin
class Student(Person, LoggingMixin):
    def __init__(self, name, age, roll):
        super().__init__(name, age)
        self.roll = roll

    def show(self):
        self.display()
        print("Roll:", self.roll)

        # Using Mixin method
        self.log()


s1 = Student("Gautam", 16, 89)
s1.show()
