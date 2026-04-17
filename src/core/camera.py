import os

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from .logic import check_cheating

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

# تحميل الموديل
model_path = os.path.normpath(
    os.path.join(os.path.dirname(__file__), "..", "models", "face_landmarker.task")
)

base_options = python.BaseOptions(model_asset_path=model_path)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

options = vision.FaceLandmarkerOptions(
    base_options=base_options,
    output_face_blendshapes=True,
    output_facial_transformation_matrixes=True,
    num_faces=1,
)

detector = vision.FaceLandmarker.create_from_options(options)


def camera():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Unable to open the camera. Check your camera connection.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Unable to read a frame from the camera.")
            break

        h, w, _ = frame.shape

        # تحويل الصورة
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

        # detection
        result = detector.detect(mp_image)
        face_center_x = None

        if result.face_landmarks:
            for face_landmarks in result.face_landmarks:
                landmarks = getattr(face_landmarks, "landmark", None)
                if not landmarks:
                    continue

                face_center_x = int(sum(lm.x for lm in landmarks) / len(landmarks) * w)

                for lm in landmarks:
                    x, y = int(lm.x * w), int(lm.y * h)
                    cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)

        if face_center_x is None:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            if len(faces) >= 1:
                x, y, fw, fh = faces[0]
                face_center_x = x + fw // 2
                for fx, fy, fw2, fh2 in faces:
                    cv2.rectangle(frame, (fx, fy), (fx + fw2, fy + fh2), (255, 0, 0), 2)

        if face_center_x is not None:
            check_cheating(face_center_x, w, frame)
        else:
            cv2.putText(
                frame,
                "No face detected",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2,
            )

        cv2.imshow("Cheating Detector - ESC to exit", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
