#### polymorphism
# what is polymorphism give one exapmle
## answer:
# class Dog:
#     def sound(self):
#         print("Dog barks")


# class Cat:
#     def sound(self):
#         print("Cat meows")


# d = Dog()
# c = Cat()

# d.sound()
# c.sound()


# # what is method overloading in python how we can achieve it in python
# class Calculator:
#     def add(self, a, b=0, c=0):
#         print(a + b + c)


# obj = Calculator()

# obj.add(10)
# obj.add(10, 20)
# obj.add(10, 20, 30)


# method of overriding give one example of child nad parent class
class Parent:
    def display(self):
        print("This is parent class")


class Child(Parent):
    def display(self):
        print("This is child class")


obj = Child()
obj.display()
