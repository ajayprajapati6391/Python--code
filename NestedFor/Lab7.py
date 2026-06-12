# 1
# 1 2
# 1 2 3
# 1 2 3 4

for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
    print()    

# 1
# 2 2
# 3 3 3
# 4 4 4 4
print()

for i in range(1,5):
    for j in range(1,i+1):
        print(i,end=" ")
    print()    

# 4 
# 3 3 
# 2 2 2 
# 1 1 1 1
print()

for i in range(4,0,-1):
    for j in range(4,i-1,-1):
        print(i,end=" ")
    print()   
