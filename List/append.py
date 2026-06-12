a=[]
a.append(10)
a.append(20)
a.append(30)
print(a)

# remove , clear

a.remove(20) # its remove particular element
print(a)
a.clear() # it remove clsall element  
print(a)

# pop , insert

x=[10,20,30,40,50,60]
print(x)
x.pop() # remove the last elemenet or index
x.pop(2)
print(x)

x.insert(2,30) # This  method is used with lists to insert an element at a specific position.
print(x)

y=[10,20,30,40,50]
y[2]=100 # The code you provided updates an element in the list y and then prints the modified list.
print(y)
