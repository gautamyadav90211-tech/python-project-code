# datatypes problem
# create a variable your name age and height and status and use correct data types
# name = "Gautam"
# age = 67
# height = 5.9
# student_status = "Good student"

# # 2  take two number from user and calculate their sum
# num_1 = int(input("enter first number: "))
# num_2 = int(input("enter second number: "))
# sum = num_1 + num_2
# print(sum)


## 3 take a prize float and quantity as a integer calculate total prize
# prize_ = float(63.8)
# quantity_ = int(2)
# total_prize = prize_ * quantity_
# print(total_prize)


# 4 convert integer into string using str()
# num_1 = int(382982)
# num_2 = int(8292)
# string_munaplication = str(num_1 + num_2)
# print(string_munaplication)

# 5 take a number from user and check it is int is not
# user_ = input("enter a number: ")
# if user_ == int:
#     print("it's integer")
# else:
#     print("it's not integer")

## create a list of 5 student and calculate total using loop
# student = [32, 44, 54, 54, 54]
# total = 0

# for num in student:
#     total += num

# print(total)

# 7 find largest number in list without usingusing max()
# number = [23, 44, 56, 7, 88, 32]

# largest = number[0]

# for num in number:
#     if num > largest:
#         largest = num

# print("Largest number:", largest)

## add three new numbers that exiting list
# number = [23, 43, 43, 43, 42, 34, 66, 76]

# number.append(90)
# number.append(29)
# number.append(100)

# print(number)

# ## remove a particular number from list
# user = [23, 34, 43, 11, 24]
# user.remove(23)
# print(user)

## create a tuple of five subject and display using loop
# student = (23, 80, 88, 97, 87)

# total = 0

# for num in student:
#     total += num

# print("Total marks:", total)

## create a setcontaining 10 number using duplicate display unique number
# numbers = {10, 20, 30, 20, 40, 50, 30, 60, 70, 10}

# print(numbers)
# print("Unique numbers:", len(numbers))

## create a dictonary containing student name age mnad marks and email
# dic = {
#     "name": "Gautam",
#     "age": 17,
#     "email": "gautamyadav@gmail.com",
#     "marks": 99,
# }


## add n
# dic = {
#     "name": "Gautam",
#     "age": 17,
#     "email": "gautamyadav@gmail.com",
#     "marks": 99,
# }

# dic["village"] = "gauay"

# print(dic)


# ## update the age of student using dic
# dic = {
#     "name": "Gautam",
#     "age": 17,
#     "email": "gautamyadav@gmail.com",
#     "marks": 99,
# }
# dic.update({"age": 78})
# print(dic)
# for value in dic.values():
#     print(value)

## create a list and seperate odd and even in other list a number
# numbers = [12, 23, 34, 45, 56, 67, 78, 89, 90]

# even = []
# odd = []

# for num in numbers:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)

# print("Even numbers:", even)
# print("Odd numbers:", odd)


# create a dictonary of five student and find higest marks using loop
# dec = {
#     "naman": 90,
#     "gautam": 97,
#     "abhi": 87,
#     "mohiy": 90,
#     "hauta": 99,
# }

# largest = 0

# for marks in dec.values():
#     if marks > largest:
#         largest = marks

# print("Highest marks:", largest)


##
# product = [{"shop": 23, "hat": 90, "honey": 980, "gold": 89, "kone": 903}]

# total = 0

# for num in product[0].values():
#     total += num

# print("Total price:", total)


# user = input("enter a number: ")
# if user == 8:
#     print("its, valid")
# elif user.uppercase():
#     print("its' valid")
# else:
#     print("its' not valid")
#     print("its' not valid")
# user = input("Enter a number or text: ")

# if user == "8":
#     print("It's valid")

# elif user.isupper():
#     print("It's valid")

# else:
#     print("It's not valid")
# dic
# dic = {
#     "name": "gautam",
#     "age": 16,
#     "marks": [12, 16, 17, 19, 10],
#     "email": "gautmayadav@gmail.com",
#     "passed": True,
# }

# # Calculate total marks
# total = 0

# for num in dic["marks"]:
#     total += num

# print("Total:", total)

# # Calculate percentage
# percentage = total / 5
# print("Percentage:", percentage)

# # Update marks
# dic.update({"marks": [15, 18, 19, 90, 90]})

# print("Updated dictionary:")

# for key, value in dic.items():
#     print(key, ":", value)


# print from 1 to 10 using loop
# for i in range(1, 11):
#     print(i)
# for i in range(10, 0, -1):
#     print(i)

# find the sum of 1 to 100 natural number
# Find the sum of 1 to 100 natural numbers

# total = 0

# for i in range(1, 101):
#     total += i

# print("Total sum:", total)

# print all even number between i to 50
# Print all even numbers between 1 and 50

# for i in range(1, 51):
#     if i % 2 == 0:
#         print(i)
for i in range(1, 51):
    if i % 2 != 0:
        print(i)
