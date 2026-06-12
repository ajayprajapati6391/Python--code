st={}
st["Name"]="Dr. Bruce Banner","Peter Parker","Tony Stark"
st["NickName"]="Hulk","Spider-Man","Iron-Man"
print(st.keys()) # It returns a view object containing all the keys of the dictionary.
print(st.values()) # Just like 101,peter
print(st.items()) # method is used with dictionaries to get all key-value pairs as a view object.

for k in st.keys():
    print(k)
for v in st.values():
    print(v)
for k,v in st.items():
    print(k,v)
     