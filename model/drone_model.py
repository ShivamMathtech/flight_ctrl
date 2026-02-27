# model/drone_model.py

from dataclasses import dataclass, field
import numpy as np
import time


@dataclass
class DroneState:
    position: np.ndarray = field(default_factory=lambda: np.zeros(3))   # x, y, z
    velocity: np.ndarray = field(default_factory=lambda: np.zeros(3))   # vx, vy, vz
    orientation: np.ndarray = field(default_factory=lambda: np.zeros(3))  # pitch, roll, yaw
    battery: float = 100.0
    signal_strength: float = 100.0
    armed: bool = False
    mode: str = "IDLE"
    timestamp: float = field(default_factory=time.time)


class DroneModel:

    def __init__(self):
        self.state = DroneState()

    def arm(self):
        self.state.armed = True
        self.state.mode = "ARMED"

    def disarm(self):
        self.state.armed = False
        self.state.mode = "DISARMED"

    def takeoff(self, altitude=10.0):
        if self.state.armed:
            self.state.position[2] = altitude
            self.state.mode = "AIRBORNE"

    def land(self):
        self.state.position[2] = 0.0
        self.state.mode = "LANDED"

    def update_timestamp(self):
        self.state.timestamp = time.time()