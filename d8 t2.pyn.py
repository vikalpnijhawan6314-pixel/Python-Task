a = float(input("enter the side: "))
b = float(input("enter the side: "))
c = float(input("enter the side: "))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("triangle is valid")
    if a==b==c:
        print("equilateral")
    elif a==b and b==c and a==c:
        print("isosle...")
    else :
        print("scalar")
else:
    print("triangle is not valid")
