st=input("Enter the string:")
find=input("Enter the sub string:")
count=0
words=st.split(" ")
for w in words:
    if(w==find):
        count=count+1
print("Find",count)    

