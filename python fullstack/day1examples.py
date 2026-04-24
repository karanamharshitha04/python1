#String reverse
str=input("Enter a string")
print(str[::-1])
#string palindrome
str=input("Enter a string")
if str==str[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
#vowels and consonents
str=input("Enter a string:")
v="aeiou"
vowelcount=0
conscount=0
for i in str:
    if i.isalpha():
        if i in v:
            vowelcount+=1
        else:
            conscount+=1
            print("vowels",vowelcount)
            print("Consonents",conscount)
#number of words in sentence
str=input("Enter a string")
w=str.split()
print("words",len(w))
#upper and lower
str=input("Enter a string")
print("upper",str.upper())
print("lower",str.lower())
#frequency
str="Applebanana"
freq={}
for i in str:
    freq[i]=str.count(i)
print(freq)
#remove duplicates
str=input("Enter a string")
print("".join(set(str)))
#replace"-"
str=input("Enter a string")
r=str.replace("","-")
print(r)
#upper and lower letters
str=input("Enter a string:")
upper=0
lower=0
for i in str:
    if i.isupper():
        upper+=1
    elif i.islower():
        lower+=1
print("upper",upper)
print("lower",lower)
#longest word
str=input("Enter a string")
words=str.split()
long=max(words,key=len)
print(long)
#small word
str=input("Enter a string")
words=str.split()
small=min(words,key=len)
print(small)