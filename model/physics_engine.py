# model/physics_engine.py

import numpy as np


class PhysicsEngine:

    def __init__(self, drone_model):
        self.drone = drone_model
        self.gravity = np.array([0, 0, -9.81])
        self.wind = np.zeros(3)
        self.mass = 1.5  # kg

    def set_wind(self, wind_vector):
        self.wind = np.array(wind_vector)

    def update(self, dt):

        state = self.drone.state

        if not state.armed:
            return

        # Simplified thrust model
        thrust = np.array([0, 0, 15.0])

        # Net force
        net_force = thrust + self.mass * self.gravity + self.wind

        # Acceleration
        acceleration = net_force / self.mass

        # Update velocity
        state.velocity += acceleration * dt

        # Update position
        state.position += state.velocity * dt

        # Prevent underground
        if state.position[2] < 0:
            state.position[2] = 0
            state.velocity[2] = 0

        # Battery drain
        state.battery -= 0.01 * dt
        state.battery = max(state.battery, 0)