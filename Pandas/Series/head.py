import pandas as pd
s=pd.Series([10,20,30,40,50])
data={
    "id":[101,102,103,104,105],
    "name":["Jack","Peter","Max","Sat","Ak"],
    "course":["BCA","MCA","BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df=pd.DataFrame(data)
print(s.head(4)) # 10,20,30,40
print(df.head(3)) # 10,20,30
