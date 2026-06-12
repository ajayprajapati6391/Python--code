import pandas as pd
s=pd.Series([10,20,None,40,50])
data={
    "id":[101,102,103,None,105],
    "name":["Jack","Peter",None,"Sat","Ak"],
    "course":["BCA",None,"BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df=pd.DataFrame(data)
print(s.isnull()) # F,F,F,T,F
print(s.notnull()) # T,T,T,F,T

print(s.iloc[3]) # T,T,T,F,T

print(df.isnull())
print(df.notnull())