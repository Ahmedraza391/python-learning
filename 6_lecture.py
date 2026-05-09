# Fucntions and Recursion in Python


# make the function to get the average of three numbers 

# def get_average(num1,num2,num3):
#     sum = num1 + num2 + num3;
#     print(sum / 3);

# get_average(10,10,10)


# Practice questions (Functions) 
# WTF to print the length of list (list is a parameter)
names = ['ahmed', 'fahad', 'wahab', 'umair', 'kashif']

# def get_len(list):
#     print(len(list));

# get_len(names);



# WAF to print the elements of a list in a single line. (list is the parameter)    

# def print_list(list):
#     for item in list:   
#         print(item, end=" ")

# print_list(names);


# WAF to find the factorial of n. (n is the parameter)


def find_factorial(n):
    fact = 1;
    for item in range(1, n+1): 
        fact *= item;
    print(fact);

find_factorial(int(input("Enter any number to get the factorial ")));