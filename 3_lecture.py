# print("======= List Functions ==========")
# Lists in python
# names = ["Alice", "Bob", "Charlie", "David"];

# names.append("Ahmed")
# names.sort()
# names.sort(reverse=True)
# copyOfNames = names.copy()
# names.insert(2, "Micheal")
# names.remove("Alice")
# names.pop(0)
# names.reverse()
# names.extend(["Zara", "Yasmin"])
# names[1] = "John"
# print(names)
# print("======= List Functions ==========")

# print("======= Tuples Functions ==========")
# Tuple in python
# user = ("Ahmed", 25, 25, "Engineer", "Pakistan")

# print(user.index("Pakistan")) 
# print(user.count(25)) 

# print("======= Tuples Functions ==========")


# Practice Set Questions

# 1) Write a program to ask the user to enter names of thier 3 faverite movies and store them in a list and print the list.
# movies = []

# print("Enter Your 3 Faverite Movies")
# str1 = input("Enter First Movie Name")
# str2 = input("Enter Second Movie Name")
# str3 = input("Enter Third Movie Name")

# movies.append(str1)
# movies.append(str2)
# movies.append(str3)

# print(movies)

# 2) Write a program check the list is palindrome or not.

# list = [1, 2, 3]

# copy_list = list.copy()
# copy_list.reverse()

# if(copy_list == list):
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# 3) Write a program to count the "A" grades in following tuple

grades = ("A", "B", "C", "D", "A", "B", "A");


grades_lists = list(grades)
grades_lists.sort()
print(grades_lists)