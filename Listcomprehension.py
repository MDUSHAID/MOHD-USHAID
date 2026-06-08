#List Comprehesion
# numbers = [1,2,3,4,5,6,7,8,9,10]
# even = [x for x in numbers if x % 2 == 0]

# type_name=["odd" if x%2!=0 else "Even" for x in numbers]
# print(even)
# print(type_name)

# num=[21,43,54,-42,23,-55,23,-23,-12,34,98,27]
# result = [x if x>0 else 0 for x in num]
# print(result)

# num=[4,5,6,7,8]
# result = [x for x in num if x**2 > 50]
# print(result)

#Find Words more Than 5 Letters
words = ["apple", "elephant", "banana", "dog", "computer", "hi"]
result = [word for word in words if len(word) > 5]
print(result)






