import numpy as np
import matplotlib.pyplot as plt

class Vehicle:
    def __init__(self, x=0, y=0, theta=0, velocity=0):
        self.x = x
        self.y = y
        self.theta = theta
        self.velocity = velocity

    def move(self, dt):
        self.x += self.velocity * np.cos(self.theta) * dt
        self.y += self.velocity * np.sin(self.theta) * dt

class Controller:
    def __init__(self, path):
        self.path = path
        self.target_idx = 0

    def update(self, vehicle):
        dx = self.path[self.target_idx][0] - vehicle.x
        dy = self.path[self.target_idx][1] - vehicle.y

        dist = np.sqrt(dx**2 + dy**2)

        if dist < 0.5:
            self.target_idx = (self.target_idx + 1) % len(self.path)

        desired_theta = np.arctan2(dy, dx)
        heading_error = desired_theta - vehicle.theta

        vehicle.theta += 0.1 * heading_error
        vehicle.velocity = 0.2

path = [(0, 0), (5, 5), (10, 0)]

vehicle = Vehicle()
controller = Controller(path)

vehicle_history = []

for _ in range(300):
    controller.update(vehicle)
    vehicle.move(0.1)
    vehicle_history.append((vehicle.x, vehicle.y))

path_x = [p[0] for p in path]
path_y = [p[1] for p in path]

traj_x = [p[0] for p in vehicle_history]
traj_y = [p[1] for p in vehicle_history]

plt.plot(path_x, path_y, 'r--', label='Planned Path')
plt.plot(traj_x, traj_y, 'b', label='Vehicle Trajectory')

plt.title("Autonomous Vehicle Control")
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()