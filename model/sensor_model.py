# model/sensor_model.py

import numpy as np
import random


class SensorModel:

    def __init__(self, drone_model):
        self.drone = drone_model

    def get_gps(self):
        pos = self.drone.state.position
        noise = np.random.normal(0, 0.5, 3)
        return pos + noise

    def get_imu(self):
        orientation = self.drone.state.orientation
        noise = np.random.normal(0, 0.01, 3)
        return orientation + noise

    def update_signal(self):
        self.drone.state.signal_strength -= random.uniform(0, 0.05)
        self.drone.state.signal_strength = max(
            self.drone.state.signal_strength, 0
        )