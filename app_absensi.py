# Sistem Absensi Wajah dengan YOLO + DeepFace
# Hanya absen jika wajah cocok dengan database

import cv2
import mysql.connector
import requests
import numpy as np
import json
import tempfile
from ultralytics import YOLO
from deepface import DeepFace

# Koneksi database (coba port 3306 dulu, kalau gagal coba 3307)
ports = [3306, 3307]
db = None

for port in ports:
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="class_attendance",
            port=port
        )
        print(f"Berhasil konek ke MySQL port {port}")
        break
    except:
        print(f"Gagal konek ke port {port}")

if db is None:
    print("Gagal konek ke semua port MySQL")
    exit()

cursor = db.cursor()

# Ambil data siswa + face encodings
cursor.execute("SELECT student_id, name, face_encodings FROM students")
siswa_list = cursor.fetchall()

# Load semua encoding ke memory
known_encodings = []
known_ids = []
known_names = []

for student_id, name, encodings_json in siswa_list:
    try:
        encodings = json.loads(encodings_json)
        for encoding in encodings:
            known_encodings.append(np.array(encoding))
            known_ids.append(student_id)
            known_names.append(name)
    except:
        print(f"Warning: Gagal load encoding untuk {name}")

print(f"Berhasil load {len(known_encodings)} face encodings")

# Load model YOLO
model = YOLO("yolo11n.pt")

# Buka kamera
cap = cv2.VideoCapture(0)

# Variabel
sudah_absen = set()
url_api = "http://localhost/facein/public/api/attendance"

print("Sistem berjalan. Tekan ESC untuk keluar.")

# Loop utama
while True:
    ret, frame = cap.read()
    if not ret:
        continue
    
    # Deteksi wajah dengan YOLO
    results = model(frame, verbose=False)
    
    # Jika ada wajah terdeteksi
    if results and len(results[0].boxes) > 0:
        for box in results[0].boxes:
            if box.conf[0] > 0.5:  # Confidence > 50%
                # Ambil koordinat bounding box
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                
                # Crop wajah dari frame
                face_crop = frame[y1:y2, x1:x2]
                
                if face_crop.size == 0:
                    continue
                
                # Simpan crop ke temporary file untuk DeepFace
                try:
                    with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                        cv2.imwrite(tmp.name, face_crop)
                        tmp_path = tmp.name
                    
                    # Generate embedding dengan DeepFace
                    embedding = DeepFace.represent(
                        img_path=tmp_path,
                        model_name='VGG-Face',
                        enforce_detection=False
                    )
                    
                    if len(embedding) == 0:
                        continue
                    
                    detected_encoding = np.array(embedding[0]['embedding'])
                    
                    # Bandingkan dengan database (hitung distance)
                    min_distance = float('inf')
                    best_match = None
                    
                    for i, known_encoding in enumerate(known_encodings):
                        distance = np.linalg.norm(known_encoding - detected_encoding)
                        if distance < min_distance:
                            min_distance = distance
                            best_match = i
                    
                    # Threshold untuk match (DeepFace biasanya pakai 0.4-0.6)
                    if min_distance < 0.6 and best_match is not None:
                        student_id = known_ids[best_match]
                        nama = known_names[best_match]
                        
                        if student_id not in sudah_absen:
                            print(f"Wajah dikenali: {nama} (ID: {student_id})")
                            
                            # Kirim ke API
                            try:
                                requests.post(url_api, data={
                                    "student_id": student_id,
                                    "name": nama,
                                    "status": "HADIR"
                                }, timeout=5)
                                sudah_absen.add(student_id)
                                print(f"{nama} berhasil absen")
                            except:
                                print("Gagal kirim ke API")
                
                except Exception as e:
                    continue
    
    # Tampilkan kamera (tanpa gambar)
    cv2.imshow("Absensi", frame)
    
    if cv2.waitKey(1) == 27:  # ESC
        break

# Bersihkan
cap.release()
cv2.destroyAllWindows()
db.close()
