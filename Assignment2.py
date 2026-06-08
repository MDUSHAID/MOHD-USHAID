#WAP to input 2 numbers and perform the given tasks
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

#1.)Check if both numbers are equal
if num1 == num2:
    print("Both numbers are equal.")
else:
    print("Both numbers are not equal.")

#2.)Find the bigger number
if num1 > num2:
    print("First number is bigger.")
elif num2 > num1:
    print("Second number is bigger.")
else:
    print("Both numbers are equal.")

#3.)Check if first number is smaller than or equal to second number
if num1 <= num2:
    print("First number is smaller than or equal to second number.")
else:
    print("First number is greater than second number.")

#4.)Print first name or surname
if num1 > num2:
    for i in range(5):
        print("Mohd")      
elif num1 < num2:
    for i in range(3):
        print("Ushaid")     