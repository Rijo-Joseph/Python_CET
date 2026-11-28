a=int(input("Enter number a:"))
b=int(input("Enter number b:"))
c=int(input("Enter number c:"))

if a>=b and a>=c:
    largest=a
elif b>=a and b>=c:
    largest=b
else:
    largest=c

print("Largest number=",largest)