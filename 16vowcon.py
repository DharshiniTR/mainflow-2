s=input("enter a string:")
v=0
c=0
for char in s:
    if char=='A' or char=='E' or char=='I' or char=='O' or char=='U' or char=='a' or char=='e' or char=='i' or char=='o' or char=='u':
        v=v+1
    else:
        c=c+1
print("Vowels:",v)
print("consonant:",c)

