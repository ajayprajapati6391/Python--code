import pandas as pd
s=pd.Series([10,20,30,40,50])
def sm(s):
  return s*2; 
data={
    "id":[101,102,103,104,105],
    "name":["Jack","Peter","Max","Sat","Ak"],
    "course":["BCA","MCA","BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df=pd.DataFrame(data)
print(s.apply(sm)) # 20,40,60,80,100


print(df["id"].apply((sm))) # 10,20,30,40,50
