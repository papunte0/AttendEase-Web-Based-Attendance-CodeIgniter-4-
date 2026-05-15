import cv2
import numpy as np
import json
import requests
import mysql.connector
import torch
from facenet_pytorch import MTCNN, InceptionResnetV1
from PIL import Image

with open('face_embeddings.json', 'r') as f:
    embeddings_data = json.load(f)

for key in embeddings_data:
    embeddings_data[key]['embedding'] = np.array(embeddings_data[key]['embedding'])

mtcnn  = MTCNN(image_size=160, margin=20, min_face_size=40, keep_all=True)
resnet = InceptionResnetV1(pretrained='vggface2').eval()

def cari_kecocokan(embedding):
    best_sim = -1
    best_key = None
    for key, data in embeddings_data.items():
        sim = np.dot(embedding, data['embedding']) / (
            np.linalg.norm(embedding) * np.linalg.norm(data['embedding'])
        )
        if sim > best_sim:
            best_sim = sim
            best_key = key
    return best_key, best_sim

ports = [3306, 3307]
db = None
for port in ports:
    try:
        db = mysql.connector.connect(
            host='localhost', user='root',
            password='', database='class_attendance', port=port
        )
        print(f"Konek ke MySQL port {port}")
        break
    except:
        pass

if db is None:
    print("Gagal konek MySQL")
    exit()

cap         = cv2.VideoCapture(0)
sudah_absen = set()
url_api     = "http://localhost:8080/api/attendance"
THRESHOLD   = 0.7
frame_count = 0  # ← TAMBAHAN 1

print("Sistem berjalan. Tekan ESC untuk keluar.")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame_count += 1  # ← TAMBAHAN 2

    if frame_count % 5 == 0:  # ← TAMBAHAN 3: proses setiap 5 frame
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img_rgb)

        boxes, _     = mtcnn.detect(img_pil)
        faces_tensor = mtcnn(img_pil)

        if faces_tensor is not None and boxes is not None:
            for i, face_tensor in enumerate(faces_tensor):
                embedding = resnet(face_tensor.unsqueeze(0)).detach().numpy()[0]
                embedding = embedding / np.linalg.norm(embedding)

                key, similarity = cari_kecocokan(embedding)
                x1, y1, x2, y2 = [int(v) for v in boxes[i]]

                if similarity >= THRESHOLD:
                    data       = embeddings_data[key]
                    student_id = data['student_id']
                    nama       = data['name']
                    warna      = (0, 255, 0)

                    if student_id not in sudah_absen:
                        print(f"Dikenali: {nama} (sim: {similarity:.3f})")
                        try:
                            requests.post(url_api, data={
                                'student_id': student_id,
                                'status':     'HADIR'
                            }, timeout=5)
                            sudah_absen.add(student_id)
                            print(f"{nama} berhasil absen")
                        except:
                            print("Gagal kirim ke API")
                else:
                    nama  = "Unknown"
                    warna = (0, 0, 255)

                cv2.rectangle(frame, (x1, y1), (x2, y2), warna, 2)
                cv2.putText(frame, f"{nama} ({similarity:.2f})",
                            (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, warna, 2)

    cv2.imshow("AttendEase - Tekan ESC", frame)
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
db.close()