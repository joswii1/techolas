n=int(input("enter the num:"))
r=0
temp=n
while n>0:
    d=n%10
    r=r*10+d
    n=n//10
if temp==r:
    print(f"{temp} is a palindrome")
else:
    print(f"{temp} is not a palindrome")    