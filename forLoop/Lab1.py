#If condition code")
a=int(input("Enter the number"))
if(a>=60):
    a-=20
    print("welcome")
print(a)

#Two number Swape code
num1=int(input("Ener first number:"))
num2=int(input("Enter the secnd number:"))
num1=num1+num2
num2=num1-num2
num1=num1-num2
print("a={0},b{1}".format(num1,num2))

#Calculate simple intrest code
p=int(input("Enter the principal amount:"))
r=float(input("Enter the rate:"))
t=int(input("Enter the time"))
si=(p*r*t)/(100*12)
print("Simple intrest:",si)
