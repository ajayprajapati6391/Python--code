import pandas as pd
s=pd.Series([10,20,30,40,50])
def sm(s):
  if(s>30):
    return s; 
  else:
    return 0
data={
    "id":[101,102,103,104,105],
    "name":["Jack","Peter","Max","Sat","Ak"],
    "course":["BCA","MCA","BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df=pd.DataFrame(data)
print(s.map(sm)) # 20,40,60,80,100


print(df["id"].apply((sm))) # 10,20,30,40,50
