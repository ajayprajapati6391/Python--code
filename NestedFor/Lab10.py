# 1 1 1 1
# 2 2 2
# 3 3
# 4
for i in range(1,5):
    for j in range(i,5):
        print(i,end=" ")
    print()    

# 4
# 4 3
# 4 3 2
# 4 3 2 1
print()

for i in range(4,0,-1):
    for j in range(4,i-1,-1):
        print(j,end=" ")
    print()    

# 1
# 2 3
# 4 5 6
# 7 8 9 10
print()

s=0
for i in range(1,5):
    for j in range(1,i+1):
        s=s+1
        print(s,end=" ")
    print()

# 2
# 4 6
# 8 10 12
print()

s=0
for i in range(1,4):
    for j in range(1,i+1):
        s+=2
        print(s,end=" ")
    print()    




