# # Example 1
import numpy as np
x=np.array([10,20,30,40])
y=np.array((10,20,30,40))
print(x,type(x))
print(y,type(y))

#Example 2
x=np.array([10,20,30]) # This is a 1D array
print(x[0],x[1],x[2])  # elements accessed with a single index.

y=np.array([[10,20],[30,40]]) #This is a 2D array (matrix).
print(y[0][0],y[0][1],y[1][0],y[1][1]) #Access pattern: y[row, column]

z=np.array([[[10,20],[30,40]]]) # This is a 3D array.
print(z[0,0,0],z[0,0,1],z[0,1,0],z[0,1,1]) # Access pattern: z[layer, row, column]

#Example 3
print(x.ndim,x.shape,x.size) # size tell the how many element [4]
print(y.ndim,y.shape,y.size) 
print(z.ndim,z.shape,z.size)