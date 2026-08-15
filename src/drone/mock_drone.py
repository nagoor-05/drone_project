"""Mock Tello drone used when physical hardware is unavailable."""


class MockDrone:
    def __init__(self):
        self.connected = False
        self.flying = False
        self.battery = 100
        self.command_history = []

    def _record(self, command):
        self.command_history.append(command)
        print(f"[MOCK DRONE] {command}")

    def connect(self):
        self.connected = True
        self._record("connect")
        return True

    def get_battery(self):
        self._record("get_battery")
        return self.battery

    def takeoff(self):
        if not self.connected:
            raise RuntimeError("Drone is not connected.")

        if self.flying:
            raise RuntimeError("Drone is already flying.")

        self.flying = True
        self._record("takeoff")

    def land(self):
        if not self.flying:
            raise RuntimeError("Drone is not flying.")

        self.flying = False
        self._record("land")

    def move_forward(self, distance):
        self._require_flying()
        self._record(f"move_forward {distance} cm")

    def move_back(self, distance):
        self._require_flying()
        self._record(f"move_back {distance} cm")

    def move_left(self, distance):
        self._require_flying()
        self._record(f"move_left {distance} cm")

    def move_right(self, distance):
        self._require_flying()
        self._record(f"move_right {distance} cm")

    def move_up(self, distance):
        self._require_flying()
        self._record(f"move_up {distance} cm")

    def move_down(self, distance):
        self._require_flying()
        self._record(f"move_down {distance} cm")

    def rotate_clockwise(self, degrees):
        self._require_flying()
        self._record(f"rotate_clockwise {degrees} degrees")

    def rotate_counter_clockwise(self, degrees):
        self._require_flying()
        self._record(f"rotate_counter_clockwise {degrees} degrees")

    def end(self):
        if self.flying:
            self.land()

        self.connected = False
        self._record("disconnect")

    def _require_flying(self):
        if not self.connected:
            raise RuntimeError("Drone is not connected.")

        if not self.flying:
            raise RuntimeError("Drone must be flying for this command.")