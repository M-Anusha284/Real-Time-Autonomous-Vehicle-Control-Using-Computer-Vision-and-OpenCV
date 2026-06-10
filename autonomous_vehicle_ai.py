import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    edges = cv2.Canny(blur, 50, 150)

    lines = cv2.HoughLinesP(
        edges,
        1,
        np.pi/180,
        50,
        minLineLength=50,
        maxLineGap=10
    )

    center_x = frame.shape[1] // 2

    decision = "STRAIGHT"

    if lines is not None:

        avg_x = []

        for line in lines:
            x1, y1, x2, y2 = line[0]

            cv2.line(frame,
                     (x1, y1),
                     (x2, y2),
                     (0, 255, 0),
                     3)

            avg_x.append((x1 + x2) // 2)

        lane_center = int(np.mean(avg_x))

        cv2.line(frame,
                 (lane_center, 0),
                 (lane_center, frame.shape[0]),
                 (255, 0, 0),
                 2)

        if lane_center < center_x - 40:
            decision = "LEFT"

        elif lane_center > center_x + 40:
            decision = "RIGHT"

        else:
            decision = "STRAIGHT"

    cv2.putText(
        frame,
        f"Decision: {decision}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2
    )

    cv2.imshow("Autonomous Vehicle AI", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()