"""Unified drone controller."""

from djitellopy import Tello as RealTello
from djitellopySim import Tello as SimTello

from src.drone.config import (
    DRONE_MODE,
    DEFAULT_DISTANCE_CM,
    DEFAULT_ROTATION_DEGREES,
    MIN_TAKEOFF_BATTERY,
)
from src.drone.mock_drone import MockDrone


class DroneController:
    def __init__(self, mode=DRONE_MODE):
        self.mode = mode.lower()

        if self.mode == "mock":
            self.drone = MockDrone()

        elif self.mode == "simulator":
            self.drone = SimTello()

        elif self.mode == "real":
            self.drone = RealTello()

        else:
            raise ValueError(
                "Invalid drone mode. "
                "Use 'mock', 'simulator', or 'real'."
            )

        self.connected = False
        self.flying = False

    def connect(self):
        self.drone.connect()
        self.connected = True

        battery = self.get_battery()

        print(
            f"Drone connected in '{self.mode}' mode. "
            f"Battery: {battery}%"
        )

        return battery

    def get_battery(self):
        self._require_connected()

        return self.drone.get_battery()

    def takeoff(self):
        self._require_connected()

        battery = self.get_battery()

        if battery < MIN_TAKEOFF_BATTERY:
            raise RuntimeError(
                f"Battery too low for takeoff: {battery}%"
            )

        self.drone.takeoff()
        self.flying = True

        print("Drone takeoff successful.")

    def land(self):
        self._require_connected()

        if not self.flying:
            raise RuntimeError(
                "Drone is not currently flying."
            )

        self.drone.land()
        self.flying = False

        print("Drone landed.")

    def move_forward(
        self,
        distance=DEFAULT_DISTANCE_CM
    ):
        self._require_flying()
        self.drone.move_forward(distance)

    def move_backward(
        self,
        distance=DEFAULT_DISTANCE_CM
    ):
        self._require_flying()
        self.drone.move_back(distance)

    def move_left(
        self,
        distance=DEFAULT_DISTANCE_CM
    ):
        self._require_flying()
        self.drone.move_left(distance)

    def move_right(
        self,
        distance=DEFAULT_DISTANCE_CM
    ):
        self._require_flying()
        self.drone.move_right(distance)

    def move_up(
        self,
        distance=DEFAULT_DISTANCE_CM
    ):
        self._require_flying()
        self.drone.move_up(distance)

    def move_down(
        self,
        distance=DEFAULT_DISTANCE_CM
    ):
        self._require_flying()
        self.drone.move_down(distance)

    def rotate_clockwise(
        self,
        degrees=DEFAULT_ROTATION_DEGREES
    ):
        self._require_flying()
        self.drone.rotate_clockwise(degrees)

    def rotate_counter_clockwise(
        self,
        degrees=DEFAULT_ROTATION_DEGREES
    ):
        self._require_flying()
        self.drone.rotate_counter_clockwise(
            degrees
        )

    def disconnect(self):
        if self.flying:
            self.land()

        if hasattr(self.drone, "end"):
            self.drone.end()

        self.connected = False

        print("Drone disconnected.")

    def _require_connected(self):
        if not self.connected:
            raise RuntimeError(
                "Drone is not connected."
            )

    def _require_flying(self):
        self._require_connected()

        if not self.flying:
            raise RuntimeError(
                "Drone must be flying "
                "before movement commands."
            )