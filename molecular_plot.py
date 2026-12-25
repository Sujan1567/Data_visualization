import matplotlib.pyplot as plt
from randomwalk import RandomWalk

while True:
    rw = RandomWalk(5000)
    rw.fill_walk()

    plt.style.use("classic")
    fig, ax = plt.subplots()
    point_numbers = range(rw.num_points)
    ax.plot(rw.X_values, rw.Y_values, color="green", linewidth=2)


    # plt.show()
    plt.savefig("molecular.png", bbox_inches="tight")

    keep_running = input("you want to continue y/n?")
    if keep_running == "n":
        break