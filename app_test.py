# Test kamera dan YOLO tanpa database
# Untuk cek apakah sistem berjalan dengan baik

import cv2
from ultralytics import YOLO

# Load model YOLO
print("Loading YOLO...")
model = YOLO("yolo11n.pt")
print("YOLO ready!")

# Buka kamera
print("Opening camera...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Gagal buka kamera!")
    exit()

print("Camera ready!")
print("Tekan ESC untuk keluar")

# Loop utama
while True:
    ret, frame = cap.read()
    if not ret:
        print("Gagal baca frame")
        continue
    
    # Deteksi dengan YOLO
    results = model(frame, verbose=False)
    
    # Cek jika ada wajah terdeteksi
    if results and len(results[0].boxes) > 0:
        count = 0
        for box in results[0].boxes:
            if box.conf[0] > 0.5:
                count += 1
        if count > 0:
            print(f"Terdeteksi {count} wajah")
    
    # Tampilkan kamera
    cv2.imshow("Test Kamera", frame)
    
    if cv2.waitKey(1) == 27:  # ESC
        break

# Bersihkan
cap.release()
cv2.destroyAllWindows()
print("Test selesai!")
