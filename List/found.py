num1=eval(input("Enter the element = "))
num2=int(input("Enter the element which you want to search = "))
count=0
for i in range(0,len(num1)):
    if(num2==num1[i]):
     count=count+1
if(count != 0): 
    print("Element is ",count," times fount")
else:
    print("Element is not found ")
