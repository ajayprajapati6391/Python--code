# Example 1
import numpy as ap
x=ap.array([10,20,30,40,50,60])
print(x[0:]) # from index 0 to the end (includes all elements)
print(x[:6]) # from index 0 to index 5 (exclusive) 0,1,2,3,4,5,
print(x[0:4]) # from index 0 to index 3 (exclusive) → elements 0,1,2,3
print(x[:4])  # from index 0 to index 4(exclusive)
print(x[1:3]) # from index 1 to index 3(exclusive)

# Example 2
x=ap.array([10,20,30,40,50,60])  # from index 0 to 6 (exclusive), step = 2 → [10 30 50]
print(x[0:6:2])
print(x[:]) # all element print
print(x[-6:-1]) #[10,20,30,40,50]
print(x[5::-1]) #[60,50,40,30,20,10]
print(x[-1::-1]) #[60,50,40,30,20,10]
print(x[1:-1]) #[20,30,40,50]