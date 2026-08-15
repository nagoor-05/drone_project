from src.drone.controller import DroneController


def main():
    drone = DroneController(mode="simulator")

    drone.connect()

    print("Battery:", drone.get_battery())

    drone.takeoff()

    drone.move_up(30)
    drone.move_forward(100)

    drone.rotate_clockwise(90)

    drone.move_right(50)
    drone.move_backward(50)

    drone.land()

    drone.disconnect()


if __name__ == "__main__":
    main()