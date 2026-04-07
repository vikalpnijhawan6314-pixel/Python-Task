a = int(input("enter the number: "))
b = int(input("enter the number: "))
c = int(input("enter the number: "))
d = int(input("enter the number: "))

if a > b and a > c and a > d:
    print("a is largest")
elif b > a and b > c and b > d:
    print("b is largest")
elif c > a and c > b and c > d:
    print("c is largest")
else:
    print("d is largest")
