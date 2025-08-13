l=list(map(int,input("enter list of elements:").split()))
u=[]
for i in l:
    if i not in u:
        u.append(i)
print("after removing duplicates:",u)
        
