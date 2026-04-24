#reverse number
d=int(input("Enter a number"))
print(int(str(d)[::-1]))
#palindrome
d=int(input("Enter a number"))
if str(d)==str(d)[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
#sum
n=int(input("Enter a number"))
sum=0
while n>0:
    d=n%10
    sum+=d
    n=n//10
    print("Sum of numbers",sum)
#product
n=int(input("Enter a number"))
prod=0
while n>0:
    d=n%10
    prod*=d
    n=n//10
    print("product of numbers",prod)
#largest number
n=input("Enter a number: ")
print("Largest digit is:",max(n))
#Smallest digit
n=input("Enter a number: ")
print("smallest digit is:",min(n))
#Armstrong
n=int(input("Enter number: "))
print("Armstrong number" )
if n==sum(int(d)**len(str(n))
    for d in str(n)):
        print("Not Armstrong")
#count digits
n=input("Enter a number")
count=len(n)
print(count)
#even or odd
n=int(input("Enter a number"))
if(n%2==0):
    print("Even")
else:
    print("Odd")
#perfect number
n=int(input("Enter number:"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum+=i
if sum==n:
    print("Perfect number")
else:
    print("Not a perfect number")