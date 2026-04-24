#task
lst=[]
t1=(input("Enter task1"))
t2=(input("Enter task2"))
t3=(input("Enter task3"))
lst=[t1,t2,t3]
print(lst)
lst.append("walking")
print(lst)
lst.insert(3,"sleeping")
print(lst)
lst.pop(2)
print(lst)
lst.sort()
print(lst[-1:-5:-1])
print(lst)
