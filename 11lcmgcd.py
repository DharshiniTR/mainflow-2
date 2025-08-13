import math
a=int(input("enter a:"))
b=int(input("enter b:"))
gcd=math.gcd(a,b)
lcm=(a*b)//gcd
print("LCM:",lcm)
print("GCD:",gcd)