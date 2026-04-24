#if and else
a=int(input("Enter the number"))
if(a>=18):
    print("eligible for vote")
else:
    print("not eligible for vote")

#elif
marks=int(input("Enter the marks"))
if(marks>=90):
    print("Distinction")
elif(marks>=80):
    print("First")
elif(marks>=70):
    print("Second")
elif(marks>=60):
    print("Third")
elif(marks>=35):
    print("pass")
else:
    print("fail")

#nested if else
m=int(input("Enter marks"))
if(m>=35):
    print("pass")
    if(m>=90):
        print("Distinction")
    elif(marks>=80):
        print("First class")
else:
    print("Fail")