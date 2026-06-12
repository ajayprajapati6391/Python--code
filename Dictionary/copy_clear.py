x={"a":1,"b":2}
y=x.copy()
y["c"]=3
print(x)
print(y)

x.clear()
print(x)
print(y)