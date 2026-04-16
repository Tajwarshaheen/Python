marks = [89,56,556,7.65,65,5]
print(marks)
print(type(marks))
print(len(marks))

students = ["Tajwar",19,"Balghar"]
print(students[0])
students[0] = "Baghi"
print(students)

list = [1,12,20,23]
# add value
list.append(14)
# assending value
print(list.sort())
# dessending value
print(list.sort(reverse=True))
# remove index
list.remove(12)
print(list)
# tupple value
tup = (1,2,34,3,4,4,5,)
tup.count(tup)
print(tup)
# tuple slicing 
print(tup[1:6])
print(type(tup))
value = (4,)
print(value)
print(type(value))