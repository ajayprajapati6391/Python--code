#  5 * * * *
#  * 4 * * *
#  * * 3 * *
#  * * * 2 *
#  * * * * 1

for i in range(5,0,-1):
    for j in range(5,0,-1):
        if(i==j):
            print(j,end=" ")
        else:
            print("*",end=" ")
    print()             

# 4 4 4 4
# 3 3 3 3
# 2 2 2 2
# 1 1 1 1
print()

for i in range(4,0,-1):
    for j in range(4,0,-1):
        print(i,end=" ")
    print()   

# * * * * 5 
# * * * 4 *
# * * 3 * *
# * 2 * * *
# 1 * * * *
print()

for i in range(5,0,-1):
    for j in range(1,6):
        if(i==j):
            print(j,end=" ")
        else:
            print("*",end=" ")
    print()        
