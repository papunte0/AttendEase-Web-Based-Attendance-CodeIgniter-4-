import cv2
import mediapipe as mp
from mediapipe.python.solutions import face_detection as mp_face_detection

class FaceDetector:
    def __init__(self, min_confidence=0.6):
        self.detector = mp_face_detection.FaceDetection(
            model_selection=0,
            min_detection_confidence=min_confidence
        )

    def detect_faces(self, frame):
        # MediaPipe butuh RGB!
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.detector.process(rgb_frame)
        
        bboxes = []
        if results.detections:
            for detection in results.detections:
                bbox = detection.location_data.relative_bounding_box
                ih, iw, _ = frame.shape
                # Balikin koordinat relatif ke pixel
                x, y, w, h = int(bbox.xmin * iw), int(bbox.ymin * ih), \
                             int(bbox.width * iw), int(bbox.height * ih)
                bboxes.append((x, y, w, h))
        return bboxes
