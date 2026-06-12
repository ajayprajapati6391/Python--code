# 1
def sumvalue(a,b):
    c=a+b
    return c
a=int(input("Enter the first number "))
b=int(input("Enter the second number "))    
sum=sumvalue(a,b)
print("Sum is ",sum) 

# 2-----

def calcu(a,b):
    v=a+b
    x=a-b
    y=a*b
    z=a/b
    return v,x,y,z
v,x,y,z=calcu(20,10)
print(v,x,y,z)

