import pandas as pd
s=pd.Series([10,20,30,40,50])
data={
    "id":[101,102,103,104,105],
    "name":["Jack","Peter","Max","Sat","Ak"],
    "course":["BCA","MCA","BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df=pd.DataFrame(data)
print(s.sort_values()) # 10,20,30,40,50
print(s.sort_values(ascending=False)) # 50,40,30,20,10 

print(df.sort_values(by="name")) 
