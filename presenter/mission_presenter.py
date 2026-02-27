# presenter/mission_presenter.py

import numpy as np


class MissionPresenter:

    def __init__(self, mission_model, drone_model, view):
        self.mission_model = mission_model
        self.drone_model = drone_model
        self.view = view

    # -------------------------
    # Mission Controls
    # -------------------------
    def add_waypoint(self, x, y, z):
        self.mission_model.add_waypoint(x, y, z)

    def start_mission(self):
        self.mission_model.start()
        self.drone_model.state.mode = "AUTO"

    def stop_mission(self):
        self.mission_model.stop()
        self.drone_model.state.mode = "IDLE"

    # -------------------------
    # Mission Update Loop
    # -------------------------
    def update(self, dt):

        if not self.mission_model.active:
            return

        target = self.mission_model.get_current_target()
        if target is None:
            return

        current_pos = self.drone_model.state.position
        target_pos = np.array(target)

        direction = target_pos - current_pos
        distance = np.linalg.norm(direction)

        if distance < 1.0:
            self.mission_model.next_waypoint()
            return

        direction = direction / distance

        # Simple auto navigation velocity
        speed = 5.0
        self.drone_model.state.velocity = direction * speed