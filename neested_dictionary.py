student= {
    "Name ": "Tajwar",
    "Roll" : "9th ",
    "Subjects" : {
        "Math" : 98,
        "Physics" : 78,
        "Chemistry" : 87,
        "Computer" : 99,
    },
    "Age": 23,
}
student.update({"City " : "Balghar"})
print(type(student))
print(student)
print("Age :",student["Age"])
print( "Keys :",list(student.keys()))
print("lenght :",len(student))
print( "Marks :",student["Subjects"]["Math"])
print("values :",student.values())
print("Items :",student.items())
print("Keys :", student.keys())
print("Updates :",student.update())

# list_1 = [
#     1,2,4,5,6,7,5,3,4
# ]
# list_1.sort()
# print(list_1)