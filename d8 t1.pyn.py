# Convert strings to numbers
a = float(input("enter the side: "))
b = float(input("enter the side: "))
c = float(input("enter the side: "))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("triangle is valid")
else:
    print("triangle is not valid")
