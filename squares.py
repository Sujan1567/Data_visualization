import matplotlib.pyplot as plt

input_numbers =[1,2,3,4,5]
sqaure = [1,4,9,16,25]
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(input_numbers, sqaure, linewidth =3)
ax.set_title("Square numbers", fontsize=24)
ax.set_xlabel("values", fontsize=14)
ax.set_ylabel("square of value", fontsize=14)
ax.tick_params(labelsize=14)
plt.show()