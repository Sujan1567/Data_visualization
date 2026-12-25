from random import choice

class RandomWalk:
    def __init__(self, num_points=5000):
        self.num_points = num_points

        self.X_values = [0]
        self.Y_values = [0]

    def get_step(self):
        direction = choice([1,-1])
        distance = choice([0,1,2,3,4])
        return direction * distance    

    def fill_walk(self):
        while len(self.X_values) < self.num_points:
            x_step = self.get_step()

            y_step = self.get_step()

            if x_step == 0 and y_step == 0:
                continue

            x = self.X_values[-1] + x_step
            y = self.Y_values[-1] + y_step

            self.X_values.append(x)
            self.Y_values.append(y)

            

