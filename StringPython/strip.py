# strip, lstrip, rstrip

s=" Python "
print("[",s,"]")
print("[",s.strip(),"]") # Remove both side space
print("[",s.lstrip(),"]") # Remove left side space
print("[",s.rstrip(),"]") # Remove right side space

# index, rindex

st="Java"
print(st.index("a")) # Find the index of given string 
print(st.rindex("a")) # Find the last index of given string

# startwith, endwith, 

st2="Python-study"
print(st2.startswith("Python")) # method is used to check whether a string starts with a specified prefix ,it return true or false
print(st2.endswith("study")) # method is used to check whether a string end with a specified prefix

# count , replace

st1="java"
print(st1.count("a")) # it count the given string
print(st1.replace("a","x")) # it replace the string 

# find , rfind
st3="java"
print(st3.find("a")) # Find the index given string
print(st3.rfind("a")) # Find the last index given index
