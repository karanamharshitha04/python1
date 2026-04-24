#for loop
list1=["Pink panther","natasha","dr strange"]
for i in list1:
    print(i)
print("out of the loop")
#
tp1=(1,2,3)
for i in tp1:
    print("Hello")
#
dict1={
    "name":"Tony",
    "age":22,
    "place":"black town"
}
for i in dict1:
    print("key:",i)
    print("value:",dict1[i])
#
lst=[1,"hello",45.9,True,3+5j]
for i in lst:
    print(type(i))
#adding positive values only
lst=[150.0,-30.00,200.00,50.75,-10.00,300.25]
sum=0
for i in lst:
    if(i>0):
        sum+=i
print("adding of all positive nums",sum)
#
studs_rec=[
    ('Alice',{'Math':92,'Science':80}),
    ('Bob',{'Math':85,'Science':95}),
    ('Charlie',{'Math':78,'Science':82})
]
for i in studs_rec:
    for j in i[1]:
        if i[1][j]>=90:
            print(i[0],i[1][j])
#break and continue
lst=["a","b","c"]
for i in lst:
    if(i=="b"):
        break
    print(i)
#
lst=["a","b","c"]
for i in lst:
    if(i=="b"):
        continue
    print(i)
#
lst=["a","b","c"]
for i in lst:
    print(i)
    if(i=="b"):
        break
#
lst=["a","b","c"]
for i in lst:
    print(i)
    if(i=="b"):
        continue
#while
a=1
while(a<=3):
    print(a)
    a+=1
#
a=1
while(a<=3):
    print(a)
    if(a==-4):
        break
    a-=1
 #
lst=["Thor","Tony","naruto"]
i=0
while(i<len(lst)):
    print(lst[i])
    i+=1
       

    

        



    
