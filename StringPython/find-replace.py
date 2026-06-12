st=input("Enter the string :")
find=input("Enter the sub string :")
rpl=input("Enter the string which you want to replace :")
word=st.split(" ")
for i in range (0,len(word)):
    if(word[i]==find):
        word[i]=rpl
print(" ".join(word))        