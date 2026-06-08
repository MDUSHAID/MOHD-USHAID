# PRINT TABLE
# a=int(input("Enter the table: "))
# b=int(input("Enter the end of table: "))
# for i in range(1,b+1):
#     print(a,"*",i,"=",a*i)

# PRINT STAR
for i in range(0,5):
    for j in range(0,i+1):
        print("*",end='')
    print()

# WHILE LOOP
# i=0
# while i<20:
#     print(i)
#     i=


# String - set of characters, numbers and some special characters
name=input("Enter your name: ")
print(len(name))
for i in range(0,len(name)):
    print(name)

#METHODS
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())
print(name.swapcase())
print(name.endswith('Us')) #true False Answer
