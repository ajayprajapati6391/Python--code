# Example
import numpy as np
x=np.array([10,20,30,40])
print(x[0],x[1],x[2],x[3])

for n in x:
    print(x)

# Example 2
y=np.array([[10,20],[20,30]])
print(y[0][0],y[0][1])
print(y[0,0],y[0,1])    

for m in y:
    for n in m:
        print(n,end=" ")
    print(" ")    