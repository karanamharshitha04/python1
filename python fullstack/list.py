fruits=["Mango","Grapes","Apple",25,2.5,999]
print(fruits)
print(fruits[2])
print(fruits[2][4])
print(fruits[0][3])
lst=["thor","hulk",["apple",234,"mango",57.8],"natasha"]
print(lst)
print(lst[2][2])
print(lst[2][2][2])
fruits[1]="cherry"
print(fruits)
lst1=["a","b","c"]
lst2=lst1
print(lst1)
print(lst2)
lst1[1]="cherry"
print(lst1)
print(lst2)
#shallow copy
lst1=["a","b","c"]
lst2=lst1.copy()
print(lst1)
print(lst2)
#deep copy
import copy as cp
lst1=["a","b",["thor","tony","bruce"],"c"]
lst2=cp.deepcopy(lst1)#deep copy
print(lst1)
print(lst2)
lst1=[1,2,3]
lst2=[4,5,6]
lst3=lst1+[5]
print(lst3)
lst1=[1,2,3]
lst2=[4,5,6]
lst3=lst1*5
print(lst3)
#list methods
lst4=[45,78,3,5,2,3]
print(max(lst4))
print(min(lst4))
lst5=["thor","tony","hulk","hawkeye","natasha"]
print(max(lst5))
print(min(lst5))
#append
lst6=["tony","captain"]
lst6.append("Spiderman")
print(lst6)
lst7=[45,"thor","tony","hulk","hawkeye","natasha"]
lst7.pop()
print(lst7)
lst7.pop(3)
print(lst7)
#nested list
lst1=["a","b",["thor","tony","bruce"],"c"]
lst1[2].pop(2)
print(lst1)
#insert
avengers=["Tony","hulk","naruto"]
avengers.insert(2,"captain")
print(avengers)
#task
lst=[]
t1=(input("Enter task1"))
t2=(input("Enter task2"))
t3=(input("Enter task3"))
lst=[t1,t2,t3]
print(lst)
lst.append("Walking")
print(lst)
print(lst[-1:-5:-1])
lst.insert(3,"sleeping")
print(lst)



