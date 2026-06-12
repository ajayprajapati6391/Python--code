st1=input("Enter the first string:")
st2=input("Enter the second string:")
f=1
if(len(st1)==len(st2)):
    for c in st1:
        if(st1.count(c)==st2.count(c)):
            f=0
        else:
            f=1
            break

if(f==0):
    print("Matched")
else:
    print("Not Matched")    