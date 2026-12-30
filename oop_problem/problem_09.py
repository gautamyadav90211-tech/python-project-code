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
# for i in range(1, 51):
#     if i % 2 != 0:
#         print(i)

# find the factorial of a number using loop
# num = int(input("Enter a number: "))

# factorial = 1

# for i in range(1, num + 1):
#     factorial *= i

# print("Factorial:", factorial)


## check wether a number is prime or ot
# Check whether a number is prime or not

# user = int(input("Enter a number: "))

# if user <= 1:
#     print("It's not prime")

# else:
#     for i in range(2, user):
#         if user % i == 0:
#             print("It's not prime")
#             break
#     else:
#         print("It's prime")


### calculate the sum of digit of a number
# user = int(input("Enter a number: "))

# total = 0

# while user > 0:
#     digit = user % 10
#     total += digit
#     user //= 10

# print("Sum of digits:", total)


# # reverse a number using loop
# user = int(input("Enter a number: "))

# reverse = 0

# while user > 0:
#     digit = user % 10
#     reverse = reverse * 10 + digit
#     user = user // 10

# print("Reverse number:", reverse)


# find the largest number in a lsit
# numbers = [12, 32, 33, 89, 34]

# largest = numbers[0]

# for num in numbers:
#     if num > largest:
#         largest = num

# print("Largest number:", largest)

# find the sum of even number in a list
# find the sum of even numbers in a list

# number = [23, 80, 39, 20, 30]

# even = []
# total = 0

# for num in number:
#     if num % 2 == 0:
#         even.append(num)
#         total += num

# print("Even numbers:", even)
# print("Sum of even numbers:", total)


#### print multiplicatio tab;le of 7
# Print multiplication table of 7

# user = 7

# for i in range(1, 11):
#     print(user, "x", i, "=", user * i)


# # multiplaction table
# # Multiplication table
# user = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(user, "x", i, "=", user * i)


# Count numbers greater than 50 in a list

# numbers = [23, 90, 38, 98, 930, 393]

# count = 0

# for num in numbers:
#     if num > 50:
#         count += 1

# print("Numbers greater than 50:", count)


# ## print this like patren 1,12,123,1234
# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print(j, end="")
#     print()


### find the sum of square of first n numbers
# Sum of squares of first n numbers

# user = int(input("Enter a number: "))

# total = 0

# for i in range(1, user + 1):
#     total += i**2

# print("Sum of squares:", total)

# # print star pattern like parymid
# n = int(input("Enter number of rows: "))

# for i in range(1, n + 1):

#     # Print spaces
#     for j in range(n - i):
#         print(" ", end="")

#     # Print stars
#     for k in range(2 * i - 1):
#         print("*", end="")

#     print()


# find the average number in a lsit
# Find the average number in a list

# numbers = [23, 83, 90, 78, 89]

# total = 0

# for num in numbers:
#     total += num

# average = total / len(numbers)

# print("Total:", total)
# print("Average:", average)


# print the numbers in 1 to 30 that is divisible by 3
# Print numbers from 1 to 30 divisible by 3


count = 0
num = 2

while count < 5:
    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num)
        count += 1

    num += 1
