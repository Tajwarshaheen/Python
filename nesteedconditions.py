age = int(input("Enter Your Age :"))
if(age>10):
    if(age>18 and age<40):
        print("🔑🚕 Congrates You Can Create Driving Lesson.")
    elif(age>40):
        print("You are old Driver ")
else:
    print("😒Sorry Your age is unstable to Create Driving Lesson.")
