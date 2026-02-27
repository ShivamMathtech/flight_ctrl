# main.py

import sys
import signal

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt

from presenter.main_presenter import MainPresenter
from view.main_window import MainWindow   # <-- Make sure this exists


class DroneSimulatorApp:
    """
    Application bootstrapper.
    Responsible for initializing UI and Presenter.
    """

    def __init__(self):
        self.app = QApplication(sys.argv)

        # In Qt6 High DPI scaling is enabled by default.
        # Optional fine control (safe for PyQt6):
        self.app.setHighDpiScaleFactorRoundingPolicy(
            Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
        )

        # Initialize View
        self.window = MainWindow()

        # Initialize Presenter (wires logic)
        self.presenter = MainPresenter(self.window)

        # Graceful close handling
        self.window.closeEvent = self.close_event

    # --------------------------------------------
    # Start Application
    # --------------------------------------------
    def run(self):
        self.window.show()
        sys.exit(self.app.exec())

    # --------------------------------------------
    # Graceful Shutdown
    # --------------------------------------------
    def close_event(self, event):
        """
        Stop timers / threads safely before exit.
        """
        try:
            if hasattr(self.presenter, "timer"):
                self.presenter.timer.stop()
        except Exception as e:
            print("Shutdown error:", e)

        event.accept()


# --------------------------------------------
# Entry Point
# --------------------------------------------
def main():
    # Handle Ctrl+C properly
    signal.signal(signal.SIGINT, signal.SIG_DFL)

    simulator = DroneSimulatorApp()
    simulator.run()


if __name__ == "__main__":
    main()