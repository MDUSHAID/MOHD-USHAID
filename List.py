#Create a List of 10 Numbers and Print it
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# print(numbers)

#Add 59 at 3rd Location, Append 5, Print List and Length
# my_list = [1, 10, 100, 3, 6, 8]

# my_list.insert(2, 59)
# my_list.append(5)

# print("List:", my_list)
# print("Length:", len(my_list))

#Find Words Less Than 4 Letters
# words = ["cat", "apple", "dog", "sun", "tree", "hi"]

# result = [word for word in words if len(word) < 4]

# print(result)

# Count Spaces in a String
# text = input("Enter a string: ")
# spaces = text.count(" ")
# print("Number of spaces:", spaces)

#Find Common Numbers in Two Lists (Without Tuple or Set)
list_a = [1, 2, 3, 4]
list_b = [2, 3, 4, 5]
common = []
for num in list_a:
    if num in list_b:
        common.append(num)
print("Common Numbers:", common)