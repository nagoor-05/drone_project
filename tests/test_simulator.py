from djitellopySim import Tello


def main():
    drone = Tello()

    drone.connect()

    print("Battery:", drone.get_battery())

    drone.takeoff()

    drone.move_up(50)
    drone.move_forward(100)

    drone.rotate_clockwise(90)

    drone.move_forward(100)

    drone.land()


if __name__ == "__main__":
    main()