#to calculate average of 3 numbers
# def calc_avg( num1, num2, num3 ) :
#     avg = ( num1 + num2 + num3 ) / 3
#     return avg

# print("The average of three numbers is ", calc_avg( 8, 8, 8), end = " ") #end is the parameter of the 'print' function whose default value is /n
# print ("hey")

# def squar(num):
#     return num ** 2

# num = int(input("Enter a number: "))
# print("The square of this number is ", squar(num))


# def is_even(num):
#     if num % 2 == 0:
#         return True
#     else:
#         return False

# print(is_even(num))


# def foo(*args, **kwargs):
#     print(args)    # tuple
#     print(kwargs)  # dict

# foo(1, 2, a=3, b=4)


# def concat(*parts):
#     parts = list(parts)
#     for i in parts:

#         return " ".join(i)

# print(concat("Hello", "World", "Hi", 3))

# def make_power(n):
#     return lambda x: x ** n

# square = make_power(2)
# cube = make_power(3)
# print(cube(3))

# def add_to_list(x, lst=None): #Here lis
#     if lst == None:
#         lst = []
#     lst.append(x)
#     return lst
# print(add_to_list(1))
# print(add_to_list(2))

# tup = (1, 2, 3, "45")
# print(list(tup))
# print(tup)


#Program to print a term from fibonacci series
# def fib(n):
#     if n == 0: #this is base condition where recursion terminates; for the first number in a series 
#         return 0
#     if n == 1:
#         return 1
#     return fib(n-1) + fib(n-2)

# print(fib(6))

# def len_list(lst):
#     return len(lst)

# lst = [ 1, 2, 3, 4, 5 ]
# print(len_list(lst))

# def len_list(lst):
#     for i in lst:
#         print( i , end = " " )
    

# lst = [ 1, 2, 3, 4, 5 ]
# len_list(lst)

# Factorial 
# def factorial(n):
#     prod = 1
#     while n >= 1:
#         prod = prod * n
#         n -= 1
#     return prod

# print(factorial(5))

#Convert USD to NPR
def usd_npr(usd):
    return usd * 140

print(usd_npr(10))
