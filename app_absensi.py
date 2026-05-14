import cv2
import mysql.connector
import requests
import json

# Load LBPH model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read('face_model.yml')

with open('label_names.json', 'r') as f:
    label_names = json.load(f)

# Pakai cascade yang sama persis dengan train_faces.py
cascade1 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cascade2 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml')

def detect_wajah(gray):
    for cascade in [cascade1, cascade2]:
        for (sf, mn) in [(1.1, 5), (1.05, 3), (1.03, 2)]:
            faces = cascade.detectMultiScale(gray, scaleFactor=sf, minNeighbors=mn)
            if len(faces) > 0:
                terbesar = max(faces, key=lambda f: f[2] * f[3])
                return terbesar
    return None

# Koneksi MySQL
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

cap = cv2.VideoCapture(0)
sudah_absen = set()
url_api = "http://localhost:8080/api/attendance"

print("Sistem berjalan. Tekan ESC untuk keluar.")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Preprocessing sama persis seperti saat training
    gray_eq = cv2.equalizeHist(gray)

    hasil = detect_wajah(gray_eq)

    if hasil is not None:
        x, y, w, h = hasil
        # Crop hanya wajah, pakai gray yang sudah di-equalize
        face = gray_eq[y:y+h, x:x+w]
        face = cv2.resize(face, (150, 150))

        label_id, confidence = recognizer.predict(face)

        if confidence < 80:
            info = label_names[str(label_id)]
            student_id = info['student_id']
            nama = info['name']
            warna = (0, 255, 0)

            if student_id not in sudah_absen:
                print(f"Dikenali: {nama} (conf: {confidence:.1f})")
                try:
                    requests.post(url_api, data={
                        'student_id': student_id,
                        'status': 'HADIR'
                    }, timeout=5)
                    sudah_absen.add(student_id)
                    print(f"{nama} berhasil absen")
                except:
                    print("Gagal kirim ke API")
        else:
            nama = "Unknown"
            warna = (0, 0, 255)

        cv2.rectangle(frame, (x, y), (x+w, y+h), warna, 2)
        cv2.putText(frame, f"{nama} ({confidence:.0f})",
                    (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, warna, 2)

    cv2.imshow("AttendEase - Tekan ESC", frame)
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
db.close()