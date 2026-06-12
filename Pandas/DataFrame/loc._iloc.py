import pandas as pd
s=pd.Series([10,20,None,40,50])
data={
    "id":[101,102,103,None,105],
    "name":["Jack","Peter","Max","Sat","Ak"],
    "course":["BCA",None,"BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df = pd.DataFrame(data, index=["a", "b", "c", "d", "e"])
# print(s.loc["a"]) 
print(df.loc["a"]) 

# print(s.iloc[0]) 
print(df.iloc[0]) 