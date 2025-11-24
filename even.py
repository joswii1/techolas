'''v=int(input("the value"))
if v%2==0:
    {
        print("even")

    }
else:
    {
        print("odd")
    }

b=int(input("enter the vlue:"))
if b <= 30 :
    
        print("the vlue is {b} and it is less than 30")
    
age = int(input("Enter your age: "))

if age >= 18:
    print("You are old enough to vote.")
#score credits of students
score = int(input("Enter your score: "))
if score >= 90:

    print("A")

elif score >= 80:

    print("B")


elif score >= 70:

    print("C")

elif score >= 60:

    print("D")

else:

    print("F")'''

#movie ticket price based on age
age=int(input("enter your age:"))
time=int(input("enter the time like:"))

#if age <=12:
 #   print(f"the ticket price is {10-4}")
if age >=12 and time ==5:
        print(f"the ticket price is {10-6}")
elif age >=60 and time ==5:
    print(f"the ticket price is {10-3}")
elif time == 5:
    print(f"the ticket price is {10-2}")
else:
    print("the ticket price is 10")