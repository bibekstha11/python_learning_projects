x = 10
f = open('example.txt', 'w')
f.write("This is the file we created for the example purpose.\n" + "Second line.\n")
f.close()

# f = open('example.txt', 'r')
# print(f.read())
# f.close()



# lst = ["apple\n", "banana\n", "carrot\n"]
# with open("example.txt", 'a') as f:  #File access using 'with'; we don't have to close the file using close()
#     f.writelines(lst)


with open("example.txt", 'r+') as f:  #File access using 'with'; we don't have to close the file using close()
    f.seek(2)
    f.write("YZ")
    f.seek(0)               #moves back the cursor to the beginning; without seek(0) the pointer is after YZ, which is the end, so read starts from that pointer
    all_txt = f.read()
print(all_txt)

