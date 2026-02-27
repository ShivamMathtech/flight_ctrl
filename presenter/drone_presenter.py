# presenter/drone_presenter.py

import numpy as np


class DronePresenter:

    def __init__(self, drone_model, physics_engine, sensor_model, view):
        self.drone_model = drone_model
        self.physics_engine = physics_engine
        self.sensor_model = sensor_model
        self.view = view

        self.connect_signals()

    # -------------------------
    # Connect View Signals
    # -------------------------
    def connect_signals(self):
        self.view.control_panel.arm_clicked.connect(self.handle_arm)
        self.view.control_panel.takeoff_clicked.connect(self.handle_takeoff)
        self.view.control_panel.land_clicked.connect(self.handle_land)

    # -------------------------
    # Control Handlers
    # -------------------------
    def handle_arm(self):
        self.drone_model.arm()
        self.update_view()

    def handle_takeoff(self):
        self.drone_model.takeoff(altitude=10.0)
        self.update_view()

    def handle_land(self):
        self.drone_model.land()
        self.update_view()

    # -------------------------
    # Simulation Update
    # -------------------------
    def update_simulation(self, dt):
        self.physics_engine.update(dt)
        self.sensor_model.update_signal()
        self.drone_model.update_timestamp()
        self.update_view()

    # -------------------------
    # Update UI
    # -------------------------
    def update_view(self):
        state = self.drone_model.state

        altitude = state.position[2]
        speed = np.linalg.norm(state.velocity)
        orientation = state.orientation

        # Update panels
        self.view.telemetry_panel.update_telemetry(
            altitude, speed, orientation
        )

        self.view.status_bar.update_status(
            state.battery,
            state.signal_strength,
            state.mode
        )

        self.view.map_panel.update_position(
            state.position[0],
            state.position[1]
        )