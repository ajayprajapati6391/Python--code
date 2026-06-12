st1=input("Enter the first string : ")
st2=input("Enter the second string : ")
if(len(st1)==len(st2)):
    for i in range(0,len(st1)):
        f=0
        for j in range(0,len(st2)):
            if(st1[i]==st2[j]):
                f=1
    if(f==1):
        print("Same string")
    else:
        print("String is not same")              