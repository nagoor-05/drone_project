"""Camera controller for webcam and future Tello camera support."""

import cv2

from src.camera.config import (
    CAMERA_MODE,
    WEBCAM_INDEX,
    FRAME_WIDTH,
    FRAME_HEIGHT,
)


class CameraController:
    def __init__(self, mode=CAMERA_MODE):
        self.mode = mode.lower()
        self.capture = None
        self.running = False

        if self.mode not in ("webcam", "tello"):
            raise ValueError(
                "Invalid camera mode. Use 'webcam' or 'tello'."
            )

    def start(self):
        """Start the selected camera."""

        if self.mode == "webcam":
            self.capture = cv2.VideoCapture(WEBCAM_INDEX)

            if not self.capture.isOpened():
                raise RuntimeError("Unable to open webcam.")

            self.capture.set(
                cv2.CAP_PROP_FRAME_WIDTH,
                FRAME_WIDTH,
            )
            self.capture.set(
                cv2.CAP_PROP_FRAME_HEIGHT,
                FRAME_HEIGHT,
            )

            self.running = True
            print("Webcam started.")

        elif self.mode == "tello":
            raise NotImplementedError(
                "Tello camera will be enabled "
                "when physical hardware is available."
            )

    def read_frame(self):
        """Read one frame from the camera."""

        if not self.running:
            raise RuntimeError("Camera is not running.")

        success, frame = self.capture.read()

        if not success:
            raise RuntimeError(
                "Unable to read frame from camera."
            )

        return frame

    def stop(self):
        """Safely stop the camera."""

        if self.capture is not None:
            self.capture.release()

        self.capture = None
        self.running = False

        cv2.destroyAllWindows()

        print("Camera stopped.")