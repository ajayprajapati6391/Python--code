#       1
#     1 2
#   1 2 3
# 1 2 3 4
s=3
for i in range(1,5):
    for j in range(s,0,-1):
        print("  ",end=" ")
    for k in range(1,i+1):
            print(k,end=" ")
    print()
    s=s-1

# 1 2 3 4
#   1 2 3
#     1 2
#       1
print()

s=1
for i in range(4,0,-1):
    for j in range(1,s):
        print("  ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    print()
    s=s+1
