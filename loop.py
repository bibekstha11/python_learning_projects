#Program to print integers from 100 to 1
# i = 100
# while i >= 1 :
#     print(i)
#     i -= 1

#Prgram to print the mulitplication table of n.
# n = int(input("enter the no: "))
# i = 1
# j = int(input("multiplication table upto: "))
# while i <= j :
#     print(n, " * ", j, " = ", n*i)
#     i+=1


# list1 = []
# i = 1
# while i <= 10 :
#     list1.append(i**2)
#     i += 1

# print(list1)

# tup1 = (1, 4, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# j = len(tup1) 
# i = y = 0
# x = int(input("Enter the number to search: "))
# while i < j:
#     if tup1[i] == x :
#         print("the number is in index ", i)
#     else:
#         y = y+1
#     i = i + 1

# if y == j:
#     print("the number is not in the tuple")
    
#While loop to print even numbers using continue.
# i = 1
# while i <=  20:
#     if i % 2 == 1:
#         i = i + 1
#         continue
#     else:
#         print(i)
#         i += 1 


#FOR LOOP


# nums = [1, 3, 5, 7, 9]
# for elm in range(10):
#     print(elm)

#Program to print the elements of the following list using a loop:
# list1 = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# for elm in list1:
#     print(elm)
# Program to search whether x is found in the list or not
# x = 15
# for elm in list1 :
#     if elm == x:
#         print("The number is found in the list.")
#         break
# else: 
#     print("the number is not in the list")


#WAP to find the sum of first n numbers:
# n = 5
# i = sum = 0
# while i <= n:
#     sum = i + sum
#     i = i + 1
# print("The sum is ", sum)


#WAP to find the factorial of first n numbers. (using for)
n = 4
factorial = 1
for elm in range(n, 0, -1):
    factorial = elm * factorial

print(factorial)

