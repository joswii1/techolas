'''n=input("enter the vlue:")
if (n=='a' or n=='e' or n=='i' or n=='o' or n=='u' or n=='A' or n=='E' or n=='I' or n=='O' or n=='U'):
    print(f"{n} is a vowel")
else:
    print(f"{n} is a consonant")'''

#leap year
'''y=int(input("enter yer value:"))
if (y%400==0) or (y%4==0 and y%100!=0):
    print(f"{y} is a leap year")
else:
    print(f"{y} not lep year")'''''

#check mark 
n = int(input("Enter the mark: "))

if n >= 0 and n <= 100:
    #print("Valid mark")

    if n >= 90:
        print("A grade")
    elif n >= 80:
        print("B grade")
    elif n >= 70:
        print("C grade")
    elif n >= 60:
        print("D grade")
    elif n >= 40:
        print("E grade")
    else:
        print("Fail grade")
else:
    print("Invalid mark! Mark must be between 0 and 100.")