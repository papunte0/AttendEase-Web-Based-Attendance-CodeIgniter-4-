import cv2
import time

from cam import Camera
from face_detector import FaceDetector
from centroid_tracker import CentroidTracker


def main():
    # Setup
    cam = Camera(index=0, width=640, height=480)
    detector = FaceDetector(min_confidence=0.6)

    tracker = CentroidTracker(max_distance=70, max_missing=12)

    # Door line (vertical line in the middle)
    count_in = 0
    counted_ids = set()

    # store last x position for direction
    last_pos = {}  # id -> last_cx

    while True:
        frame = cam.read()
        if frame is None:
            print("Failed to read frame.")
            break

        h, w = frame.shape[:2]
        line_x = w // 2  # set line in center

        # detect faces (many)
        boxes = detector.detect_faces(frame)

        # update tracker IDs
        objects = tracker.update(boxes)

        # draw door line
        cv2.line(frame, (line_x, 0), (line_x, h), (255, 255, 0), 2)

        # for each tracked face
        for obj_id, (cx, cy) in objects.items():
            cx_int, cy_int = int(cx), int(cy)

            # direction check using last x
            prev_x = last_pos.get(obj_id, cx)
            last_pos[obj_id] = cx

            # crossing rule: left -> right counts as "IN"
            if obj_id not in counted_ids:
                if prev_x < line_x and cx >= line_x:
                    count_in += 1
                    counted_ids.add(obj_id)

            # draw ID + point
            cv2.circle(frame, (cx_int, cy_int), 5, (0, 0, 255), -1)
            cv2.putText(frame, f"ID {obj_id}", (cx_int + 8, cy_int - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        # draw count
        cv2.putText(frame, f"IN Count: {count_in}", (10, 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)

        cv2.imshow("Door Face Counter (IN only)", frame)

        key = cv2.waitKey(1) & 0xFF
        if key in (ord('q'), ord('Q')):
            break
        if key in (ord('r'), ord('R')):
            count_in = 0
            counted_ids.clear()
            last_pos.clear()

    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()