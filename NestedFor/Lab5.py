# 1 2 3 4
# 1 2 3 4
# 1 2 3 4
# 1 2 3 4

for i in range(1,5):
    for j in range(1,5):
        print(j,end=" ")
    print()

# 1 1 1 1
# 2 2 2 2
# 3 3 3 3
# 4 4 4 4 
print()

for i in range(1,5):
    for j in range(1,5):
        print(i,end=" ")
    print()

# 4 3 2 1 
# 4 3 2 1
# 4 3 2 1
# 4 3 2 1
print()
for i in range(4,0,-1):
    for j in range(4,0,-1):
        print(j,end=" ")
    print()

#  * 2 3 4 
#  1 * 3 4
#  1 2 * 4
#  1 2 3 *
print()
for i in range(1,5):
    for j in range(1,5):
        if(i==j):
            print("*",end=" ")
        else:
             print(j,end=" ")
    print()         
