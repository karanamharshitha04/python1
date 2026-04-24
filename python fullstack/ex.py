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

def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)
print(is_anagram("listen", "silent"))