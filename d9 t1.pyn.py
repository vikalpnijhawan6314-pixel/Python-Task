a=float(input("enter the unit"))
bill=0
if a <=100:
 bill=a*5
elif a<=200:
 bill=(100*5)+(a-100)*7
else:
 bill=(100*5)+(a-100)*7 + (a-200)*10

print ("bill= ", bill)