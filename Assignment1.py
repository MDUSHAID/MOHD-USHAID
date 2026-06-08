# #Write a python program that takes in a student name, class, and section. It should also take in five subject marks of the students and find the total mark and percentage. Display a result in such a way that their name, class, section, and percentage are printed.
name = input("Enter Student Name: ")
student_class = input("Enter Class: ")
section = input("Enter Section: ")

# # MARKS OF 5 SUBJECTS
num1 = float(input("Enter marks of Subject 1: "))
num2 = float(input("Enter marks of Subject 2: "))
num3 = float(input("Enter marks of Subject 3: "))
num4 = float(input("Enter marks of Subject 4: "))
num5 = float(input("Enter marks of Subject 5: "))

# #CALCULATE TOTAL AND PERCENTAGE
total = num1 + num2 + num3 + num4 + num5
percentage = (total / 500) * 100

# #RESULT
print("Name       :", name)
print("Class      :", student_class)
print("Section    :", section)
print("Total Marks:", total)
print("Percentage :", round(percentage, 2), "%")

#Input 3 numbers and return sum of them.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
sum=a+b+c
print("Sum =",sum)

#Input a number and return square of it.
num = float(input("Enter a number: "))
square = num ** 2
print("Square =", square)

#Write a program to:Take the temperature in Celsius as input (string format).Convert it into a float.
celsius_str = input("Enter temperature in Celsius: ")
# Convert it into a float
celsius = float(celsius_str)
print("Temperature as float:", celsius)

#Calculate the equivalent temperature in Fahrenheit using the formula: Fahrenheit=(Celsius×9/5)+32
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print(fahrenheit)

# Print both values
print("Temperature in Celsius:", celsius)
print("Temperature in Fahrenheit:", fahrenheit)

# Write a program to calculate the remainder when a number is divided by another number.
# Input: Two integers from the user.
# Output: Quotient and remainder.
# Program to calculate quotient and remainder

num1 = int(input("Enter the dividend: "))
num2 = int(input("Enter the divisor: "))

quotient = num1 // num2
remainder = num1 % num2

print("Quotient =", quotient)
print("Remainder =", remainder)

#Program to calculate Simple Interest

P = float(input("Enter Principal (P): "))
R = float(input("Enter Rate (R): "))
T = float(input("Enter Time (T): "))

SI = (P * R * T) / 100

print("Simple Interest =", SI)