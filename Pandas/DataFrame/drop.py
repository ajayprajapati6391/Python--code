import pandas as pd
s=pd.Series([10,20,103,40,50])
data={
    "id":[101,102,103,104,105],
    "name":["Jack","Peter","Max","Sat","Ak"],
    "course":["BCA","Max","BCA","ADCA","MCA"],
    "city":["Noida","Kanpur","Pune","lucknow","Karachi"]
}
df = pd.DataFrame(data, index=["a", "b", "c", "d", "e"])
print(df.drop("city",axis=0))