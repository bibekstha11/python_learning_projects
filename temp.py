# # First prepare a file
with open('temp.txt', 'w') as f:
    f.write('abcdefg\nhijklmno\n\npqrstu')

# # Now r+:
# with open('temp.txt', 'a+') as f:
#     first_two = f.read(2)   # reads 'ab'
#     f.seek(2)
#     # cursor is after those two chars; now write 'YZ' which overwrites next bytes
#     f.write('YZ')
#     f.seek(0)   # go back to start to see final content
#     print('final:', f.read())
with open('temp.txt', 'r') as f:
    data = f.readline()
    print(data)
    data2 = f.readline()
    print(data2)
    data3 = f.readline()
    print(len(data3))
    data4 = f.readline()
    print(data4)
    data5 = f.readline()
    print(len(data5))

''' 
This is added for a change.
Another line added.
'''