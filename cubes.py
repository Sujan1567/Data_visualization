import matplotlib.pyplot as plt

x_value=[1,2,3,4,5]
y_value=[1,8,27,64,125]
plt.style.use("seaborn-v0_8")
fig, ax=plt.subplots()
ax.plot(x_value,y_value,linewidth=3)
ax.set_title("Cube numbers", fontsize=24)
ax.set_xlabel("value", fontsize=14)
ax.set_ylabel("cube number", fontsize=14)
ax.tick_params(labelsize=14)
plt.show()