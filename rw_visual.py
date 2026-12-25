import matplotlib.pyplot as plt
from randomwalk import RandomWalk

while True:
    rw = RandomWalk(50_000)
    rw.fill_walk()

    plt.style.use("classic")
    fig, ax = plt.subplots(figsize=(15,9))
    point_numbers = range(rw.num_points)
    ax.scatter(rw.X_values, rw.Y_values, c=point_numbers, cmap=plt.cm.Blues, edgecolors="none", s=1)
    ax.set_aspect("equal")

   #viewing the starting and ending points.
    ax.scatter(0,0, c="green", edgecolors="none", s=100)
    ax.scatter(rw.X_values[-1],rw.Y_values[-1], c="red", s=100)

    #making the axes invisible.
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    plt.show()
    # plt.savefig("visual_plot.png", bbox_inches="tight")

    keep_running = input("you want to continue y/n?")
    if keep_running == "n":
        break