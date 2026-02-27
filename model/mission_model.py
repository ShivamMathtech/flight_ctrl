# model/mission_model.py

class MissionModel:

    def __init__(self):
        self.waypoints = []
        self.current_index = 0
        self.active = False

    def add_waypoint(self, x, y, z):
        self.waypoints.append((x, y, z))

    def start(self):
        if self.waypoints:
            self.active = True
            self.current_index = 0

    def stop(self):
        self.active = False

    def get_current_target(self):
        if not self.active:
            return None

        if self.current_index < len(self.waypoints):
            return self.waypoints[self.current_index]

        return None

    def next_waypoint(self):
        self.current_index += 1
        if self.current_index >= len(self.waypoints):
            self.active = False