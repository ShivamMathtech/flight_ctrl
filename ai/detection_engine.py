# ai/detection_engine.py

import random
import time
from typing import Optional, List

from ai.ai_result import Detection, AIResult


class DetectionEngine:
    """
    DetectionEngine handles object detection logic.
    
    Modes:
        - "simulation" : Random tactical detections
        - "real"       : Placeholder for real YOLO/OpenCV integration
    """

    def __init__(self, mode: str = "simulation"):
        self.mode = mode
        self.enabled = True

        # Possible simulated classes
        self.simulated_labels = [
            "Person",
            "Vehicle",
            "Truck",
            "Motorbike",
            "Unknown"
        ]

    # ==================================================
    # PUBLIC METHOD
    # ==================================================
    def run_inference(self, frame: Optional[object] = None) -> AIResult:
        """
        Runs detection on given frame.
        Frame is optional for simulation mode.
        Returns structured AIResult.
        """

        if not self.enabled:
            return AIResult([], "LOW", time.time())

        if self.mode == "simulation":
            return self._simulate_detection()

        elif self.mode == "real":
            return self._real_detection(frame)

        else:
            raise ValueError("Unsupported detection mode")

    # ==================================================
    # SIMULATION MODE
    # ==================================================
    def _simulate_detection(self) -> AIResult:

        detections: List[Detection] = []

        # 30% chance of detection per cycle
        if random.random() < 0.3:

            label = random.choice(self.simulated_labels)
            confidence = round(random.uniform(0.6, 0.99), 2)

            bbox = (
                random.randint(50, 300),   # x
                random.randint(50, 300),   # y
                random.randint(40, 120),   # width
                random.randint(40, 120)    # height
            )

            detections.append(
                Detection(
                    label=label,
                    confidence=confidence,
                    bbox=bbox
                )
            )

        threat_level = self._analyze_threat(detections)

        return AIResult(
            detections=detections,
            threat_level=threat_level,
            timestamp=time.time()
        )

    # ==================================================
    # REAL YOLO MODE (Placeholder)
    # ==================================================
    def _real_detection(self, frame) -> AIResult:
        """
        This is where you integrate YOLO or OpenCV.
        Currently placeholder.
        """

        # Example future structure:
        # results = self.yolo_model(frame)
        # parse bounding boxes
        # convert to Detection objects

        return AIResult([], "LOW", time.time())

    # ==================================================
    # THREAT ANALYSIS
    # ==================================================
    def _analyze_threat(self, detections: List[Detection]) -> str:

        if not detections:
            return "LOW"

        for det in detections:
            if det.label in ["Truck", "Unknown"]:
                return "HIGH"

        return "MEDIUM"