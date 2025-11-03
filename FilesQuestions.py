#Read and count words: Write poem.txt (3–5 lines). 
# Write a function that reads it and returns the number of words. Print the count.
# with open("poem.txt", 'r+') as f:
#     f.write("Hold fast to dreams \n For if dreams die \nLife is a broken-winged bird \nThat cannot fly\nHold fast to dreams \nFor when dreams go \nLife is a barren field \nFrozen with snow\n")
# def count_num():
#     with open("poem.txt", 'r') as f:
#         word = f.read()
#         print(word)
#         word = word.split()
#         print(word)
#         return len(word)
# print(count_num())

# with open("practice.txt", 'w') as f:
#     f.write("Hi everyone \n we are learning File I/O \n using Java.\nI like programming in Java.")
# with open("practice.txt", 'r') as f:
#     data = f.read()
#     new_data = data.replace("python", "Java")
# with open("practice.txt", 'w') as f:
#     f.write(new_data)

# print(data.find("Java"))


# with open("practice.txt", 'w') as f:
#     f.write("Hi everyone \n we are learning File I/O \n using Java.\nI like programming in Java.")



# with open("practice.txt", 'r') as f:
#     line_count = 1
#     counter = 1
#     data = f.readline()
#     if len(data) == 0:
#         print("the file is empty")
#     else:
#         while len(data) > 0:
#             if data.find(" ") != -1:
#                 counter = 0
#                 print("The searched word is in line", line_count)
#             line_count += 1
#             data = f.readline()
#         if counter == 1:
#             print("The word is not found in the file.")
    
with open("practice.txt", 'r') as f:
    data = f.read()
    new_data = data.split(",")
    print(new_data)
    for i in new_data:
        i = int(i)
        if  i % 2 == 0:
            print(i)