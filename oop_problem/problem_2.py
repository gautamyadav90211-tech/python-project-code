# # refrence variable
# # what is refrence variable ? ans: Reference variables hold the objects
# # We can create objects without reference variable as well
# # An object can have multiple reference variables
# # Assigning a new reference variable to an existing object does not create a new object


# # 2 question is how to create refrence variable for an object


# # without object refrence
# class Person:
#     def __init__(self, name, roll):
#         self.name = "gautam"
#         self.roll = 8


# s1 = Person()
# q = s1
# # multiple refrence
# # Multiple ref
# print(id(s1))
# print(id(q))

# # change attribute value with the help of 2nd object
# print(s1.name)
# print(s1.name)
# q.name = "ankit"
# print(q.name)
# print(s1.name)


# # object pass by refrence
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         print("Hi, my name is", self.name, "I am", self.age, "years old")


# def greet(person):
#     person.greet()
#     return person


# p = Person("Gautam", 16)

# x = greet(p)

# print(x.name)
# print(x.age)


# # question how to create refrence variable for an object
# class person:
#     def __init__(self, name, gender):
#         self.name = name
#         self.gender = gender
#     def greet(person):
#         print("hii my name is", person.name, "my gender is", person.gender)

#     def greet(person):
#         person.greet()
#         return person

# p = person("gautam", "male")

# x = greet(p)


# print(x.name)
# print(x.gender)
# object ko out side of class access
# class Student:
#     def __init__(self, name, roll):
#         self.name = name
#         self.roll = roll

#     def greet(self):
#         print(id(self))
#         self.name = "Gautam"
#         print(self.name)


# p = Student("Gautam", 98)

# print(id(p))
# print(p.name)
# print(p.roll)

# p.greet()

# print(p.name)
# print(id(p))


# # if we obj2 = obj1 what happen
# class Person:
#     def __init__(self, name, roll):
#         self.name = name
#         self.roll = roll

#     def display(self):
#         print("name:", self.name)
#         print("roll:", self.roll)


# p = Person("Gautam", 9)
# q = Person("Naman", 8)

# p = q
# print(p.name)
# print(q.name)

# print(id(p))
# print(id(q))


# how to pass an object function using refrence variable
# class Person:
#     def __init__(self, name, roll):
#         self.name = name
#         self.roll = roll

#     def display(self):
#         print("Name:", self.name)
#         print("Roll:", self.roll)


# def show(obj):
#     obj.display()


# p = Person("Gautam", 9)

# show(p)


# object ki mulability
# if a list mutaible how to modify element
numbers = [10, 20, 30, 40]

numbers[-1] = 100

print(numbers)
