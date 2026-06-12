import matplotlib.pyplot as plt
x=[2,4,6,8,10]
y=[3,7,2,10,0]
plt.plot(x,y,marker="*",markersize=14,linestyle="dotted",linewidth=10)
plt.title("Population Growth Rate in India")
plt.xlabel("-----> Year",labelpad=20)
plt.ylabel("-----> Population Rate")
plt.show()
