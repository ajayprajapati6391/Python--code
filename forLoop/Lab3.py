#1,2,3,4,5
for i in range(5,0,-1):
    print(i,end=",")
print()    

# 1 ,4,9,16,25
for i in  range(1,6):
  print(i*i,end=",")
print() 

#0,3,8,15,24
for i in range(1,6):
    print((i*i)-1,end=",")
print() 

#1,5,14,30,55
t=0
for i in range(1,6):   
    t+=(i*i)
    print(t,end=",")
print()

