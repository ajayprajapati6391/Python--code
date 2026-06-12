#FEBONIC SERIES

num1=0
num2=1
sm=0
print(num1,num2,end=" ")
for i in range(1,11):
    sm=num1+num2
    print(sm,end=" ")
    num1=num2
    num2=sm
    
 
