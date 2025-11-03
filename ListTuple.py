marks=[80, 65, 86, 90, 85]
list = ["banana", "litchi", "apple"]
marks.sort() #sorts the list in ascending order
marks.sort(reverse = True) #sorts the list in descending order 
marks.append(69) #it adds 69 at the last index of the list ; it doesn't replace any elements in list but just adds at the last
list.sort() #here the list has string elements so sorting works in alphabetical order
list.reverse() #It reverses the sequence of the list
list.insert(0,"cucumber")
marks.append(1)
marks.append(1)
marks.append(1)
marks.append(1)



print(marks)
print(len(marks))
list.pop(0) # It removes the element of the index 0  
print(list)
print(list[0:2])
marks.remove(1) #removes the first occurence of 1 in the marks
print(marks)
print(marks.count(1))
