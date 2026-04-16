marks = int(input("Enter Your Marks"))


if(marks<=100 and marks>90):
    print("Your Grade is A+")
elif(marks>=80 and marks<90):
    print("Your Grade is A")
elif(marks>=70 and marks<80):
    print("Your Grade is B+")
elif(marks>=60 and marks<70):
    print("Your Grade is B")
elif(marks>=50 and marks<60):
    print("your Grade is C")
elif(marks>=40 and  marks<50):
    print("Your Grade is D")
else:
    print("You are Fail Please Try Again")