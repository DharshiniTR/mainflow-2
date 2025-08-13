n=int(input("enter n:"))
s=0
while n>0:
    d=n%10
    s=s+d
    n//=10
print("Sum of digits:",s)