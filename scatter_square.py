import matplotlib.pyplot as plt

X_values = range(1, 1001)
Y_values = [x**2 for x in X_values]
plt.style.use("seaborn-v0_8")
fig, ax = plt.subplots()
ax.scatter(X_values,Y_values, c=Y_values, cmap=plt.cm.Blues, s=10)
ax.set_title("Square numbers", fontsize=24)
ax.set_xlabel("value", fontsize=14)
ax.set_ylabel("Square", fontsize=14)
ax.tick_params(labelsize=10)

ax.axis([0,1100,0,1_100_000])
ax.ticklabel_format(style="plain")

plt.show()
# plt.savefig("square_plot.png", bbox_inches="tight")
