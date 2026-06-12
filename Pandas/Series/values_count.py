import pandas as pd
s=pd.Series([10,20,10,40,50],index=['a','b','c','d','e'])
data={
    "id":[101,102,103,104,105],
    "name":["Jack","Peter","Max","Sat","Ak"],
    "course":["BCA","MCA","BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df=pd.DataFrame(data)
print(s.value_counts())
print(df.value_counts())
