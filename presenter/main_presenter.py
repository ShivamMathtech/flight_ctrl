# presenter/main_presenter.py

import time
from PyQt6.QtCore import QTimer

from model.drone_model import DroneModel
from model.physics_engine import PhysicsEngine
from model.sensor_model import SensorModel
from model.mission_model import MissionModel

from presenter.drone_presenter import DronePresenter
from presenter.mission_presenter import MissionPresenter


class MainPresenter:

    def __init__(self, view):
        self.view = view

        # -------------------------
        # Initialize Models
        # -------------------------
        self.drone_model = DroneModel()
        self.physics_engine = PhysicsEngine(self.drone_model)
        self.sensor_model = SensorModel(self.drone_model)
        self.mission_model = MissionModel()

        # -------------------------
        # Initialize Presenters
        # -------------------------
        self.drone_presenter = DronePresenter(
            self.drone_model,
            self.physics_engine,
            self.sensor_model,
            self.view
        )

        self.mission_presenter = MissionPresenter(
            self.mission_model,
            self.drone_model,
            self.view
        )

        # -------------------------
        # Connect UI-Level Signals
        # -------------------------
        self.connect_global_signals()

        # -------------------------
        # Simulation Loop
        # -------------------------
        self.last_time = time.time()

        self.timer = QTimer()
        self.timer.timeout.connect(self.simulation_loop)
        self.timer.start(50)  # 20 FPS


    # ==================================================
    # UI Connections
    # ==================================================
    def connect_global_signals(self):

        # If later you add mission buttons:
        # self.view.control_panel.start_mission_clicked.connect(
        #     self.mission_presenter.start_mission
        # )

        pass


    # ==================================================
    # Simulation Loop
    # ==================================================
    def simulation_loop(self):

        current_time = time.time()
        dt = current_time - self.last_time
        self.last_time = current_time

        # 1️⃣ Update Mission Logic (AUTO movement)
        self.mission_presenter.update(dt)

        # 2️⃣ Update Drone Physics + Sensors
        self.drone_presenter.update_simulation(dt)

        # 3️⃣ Safety Checks
        self.perform_safety_checks()


    # ==================================================
    # System Safety Layer
    # ==================================================
    def perform_safety_checks(self):

        state = self.drone_model.state

        # Battery emergency
        if state.battery <= 5:
            state.mode = "LOW_BATTERY"

        # Signal loss simulation
        if state.signal_strength <= 5:
            state.mode = "SIGNAL_LOSS"

        # Prevent negative battery
        if state.battery < 0:
            state.battery = 0