import mediapipe as mp
import cv2

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

mp_drawing = mp.solutions.drawing_utils


def track_eyes(results, frame):
    h, w, _ = frame.shape

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:

            # Find the Eyes Points
            left_eye = face_landmarks.landmark[33]
            right_eye = face_landmarks.landmark[263]

            lx, ly = int(left_eye.x * w), int(left_eye.y * h)
            rx, ry = int(right_eye.x * w), int(right_eye.y * h)

            # Draw Eyes
            cv2.circle(frame, (lx, ly), 3, (0, 255, 0), -1)
            cv2.circle(frame, (rx, ry), 3, (0, 255, 0), -1)

            center_x = (lx + rx) // 2

            from logic import check_cheating

            check_cheating(center_x=center_x, w=w, frame=frame)
            cv2.imshow("Eye Tracking", frame)
