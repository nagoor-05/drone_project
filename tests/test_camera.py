import cv2
import time
from pathlib import Path

from src.camera.camera_controller import CameraController
from src.camera.config import (
    WINDOW_NAME,
    FRAME_WIDTH,
    FRAME_HEIGHT,
)


CAPTURE_DIR = Path("assets/captures")


def main():
    camera = CameraController(mode="webcam")

    CAPTURE_DIR.mkdir(parents=True, exist_ok=True)

    previous_time = time.time()

    try:
        camera.start()

        print("Press Q to quit.")
        print("Press S to save a screenshot.")

        while True:
            frame = camera.read_frame()

            frame = cv2.resize(
                frame,
                (FRAME_WIDTH, FRAME_HEIGHT)
            )

            current_time = time.time()
            elapsed = current_time - previous_time

            fps = 1 / elapsed if elapsed > 0 else 0
            previous_time = current_time

            cv2.putText(
                frame,
                f"FPS: {fps:.1f}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2,
            )

            cv2.imshow(WINDOW_NAME, frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

            if key == ord("s"):
                filename = (
                    CAPTURE_DIR
                    / f"capture_{int(time.time())}.jpg"
                )

                cv2.imwrite(str(filename), frame)

                print(f"Saved: {filename}")

    finally:
        camera.stop()


if __name__ == "__main__":
    main()