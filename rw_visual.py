import matplotlib.pyplot as plt
from randomwalk import RandomWalk

while True:
    rw = RandomWalk()
    rw.fill_walk()

    plt.style.use("classic")
    fig, ax = plt.subplots()
    point_numbers = range(rw.num_points)
    ax.scatter(rw.X_values, rw.Y_values, c=point_numbers, cmap=plt.cm.Blues, edgecolors="none", s=15)
    ax.set_aspect("equal")
    plt.show()

    keep_running = input("you want to continue y/n?")
    if keep_running == "n":
        break