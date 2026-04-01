import cv2
import time
import os
from pathlib import Path


# ---------- WARNING BOX ----------
def draw_warning(frame, text="DOOMSCROLL DETECTED"):
    cv2.putText(
        frame,
        text,
        (50, 50),
        cv2.FONT_HERSHEY_DUPLEX,
        1.2,
        (0, 0, 255),
        3,
        cv2.LINE_AA,
    )


# ---------- PLAY VIDEO ----------
def play_video(path):
    os.startfile(str(path))  # Windows default player (audio included)


# ---------- MAIN ----------
def main():

    video_path = Path("assets/skyrim-skeleton.mp4").resolve()

    if not video_path.exists():
        print("Video not found at assets/skyrim-skeleton.mp4")
        return

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    cam = cv2.VideoCapture(0)

    if not cam.isOpened():
        print("Could not open webcam")
        return

    timer = 2.0
    no_face_start = None
    video_playing = False

    while True:
        ret, frame = cam.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        # -------- FACE NOT DETECTED --------
        if len(faces) == 0:

            if no_face_start is None:
                no_face_start = time.time()

            # Trigger only once
            if (time.time() - no_face_start >= timer) and (video_playing is False):
                play_video(video_path)
                video_playing = True

        # -------- FACE DETECTED --------
        else:
            no_face_start = None
            video_playing = False

        if video_playing:
            draw_warning(frame)

        cv2.imshow("Lock In Mode", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
