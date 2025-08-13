n=int(input("enter n:"))
f=0
for i in range(2,n):
    if n%i==0:
        f=1
        break
if f==1:
    print("False")
else:
    print("True")