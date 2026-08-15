"""Configuration values for drone control."""

# Available modes:
# "mock"       -> no GUI, command-only simulation
# "simulator"  -> 3D virtual Tello simulator
# "real"       -> physical DJI Tello drone
DRONE_MODE = "simulator"

DEFAULT_DISTANCE_CM = 30
DEFAULT_ROTATION_DEGREES = 30
DEFAULT_SPEED = 30

MIN_TAKEOFF_BATTERY = 20