# #SETS
# 1. It is a mutable data type
# 2. Unindexed
# 3. Stored the Value in unordered format
# 4. Do not Allow the Dublicate values
# 5. Defined by {} (curly) brackets
# 6. It can store heterogenous type of data

# a={}
# b={15}
# print(type(a))
# print(type(b))
# s1={20,"Vijay",35,20,"Vijay",}
# print(s1)

#traversing
# for s in s1:
#     print(s,end=" ")

# Adding element in the set
# s1.add("sumit")
# print(s1)

# Adding the multiple elements in the set
# s1.update([2,"Vikas",56])
# print(s1)

# Removing the element from the set
# s1.pop()
# print(s1)

# s1.remove(56)
# print(s1)

#Common Set Operation

a={1,2,3,4,}
b={3,4,5,6}

# Union
# intersection
# differnces
# symmetric difference

print(a | b) #union
print(a & b) # Intersection
print(a - b) # differnce elements that are present only in a
print(a ^ a) # elements that are not common in both

print(a.issubset(b))

a=set({1,2,3,4,5})
a.add(6)
print(a)