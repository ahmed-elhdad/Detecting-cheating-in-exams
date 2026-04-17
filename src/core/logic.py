import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def check_cheating(center_x, frame_width, frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    status = "No face found"

    if len(faces) > 1:
        status = "Cheating: multiple faces"
        print("⚠️ More than one person detected!")
        for x, y, w, h in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    elif len(faces) == 1:
        x, y, w, h = faces[0]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        if center_x < frame_width * 0.4:
            gaze = "Looking Left"
        elif center_x > frame_width * 0.6:
            gaze = "Looking Right"
        else:
            gaze = "Looking Forward"

        if gaze == "Looking Forward":
            status = "Safe"
        else:
            status = "Suspicious"

    cv2.putText(
        frame,
        status,
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2,
    )
    return status
