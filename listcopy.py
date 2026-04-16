list1 = [1,2,1]
list2 = ["m","a", "a" ,"m"]
list_copy_1 = list1.copy()
list_copy_1.reverse()
list_copy_2 = list2.copy()
list_copy_2.reverse()
if(list_copy_1 == list1):
    print("List 1 are Palindrome")
else:
    print(" List 1 are Not  Palindrome")
if(list_copy_2 == list2):
    print("list 2 are Palindrome")
else:
    print("list 2 are Not Palindrome")
# Count value of A
grade = ("A","B","A","C","A","B")
print(grade.count("B"))
# accending order
list = ["A","B","A","C","A","B"]
list.sort()
print(list)