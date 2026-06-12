#FATORIAL

num=int(input("Enter the number="))
t=1
for i in range(num,0,-1):
    t*=i
print(t)

#FACTOR

num=int(input("Enter the number="))
for i in range(1,num+1):
    if(num%i==0):
        print(i)

#CHEK THE PERFECT NUMBER

num=int(input("Enter the number"))
sum=0
for i in range(1,num):
    if(num%i==0):
        sum+=i
if(sum==num):
 print("This number is perfect")
else:
 print("This is not perfect")
