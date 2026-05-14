import cv2
import os
import numpy as np
import json

# Dua cascade untuk saling melengkapi
cascade1 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cascade2 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml')

def detect_wajah(gray):
    # Coba deteksi dengan berbagai cara, ambil yang berhasil
    for cascade in [cascade1, cascade2]:
        for (sf, mn) in [(1.1, 5), (1.05, 3), (1.03, 2)]:
            faces = cascade.detectMultiScale(gray, scaleFactor=sf, minNeighbors=mn)
            if len(faces) > 0:
                # Ambil wajah terbesar saja (hindari false positive)
                terbesar = max(faces, key=lambda f: f[2] * f[3])
                return terbesar
    return None

faces = []
labels = []
label_map = {}

photo_dir = 'photos'
label_id = 0

for folder_name in sorted(os.listdir(photo_dir)):
    folder_path = os.path.join(photo_dir, folder_name)
    if not os.path.isdir(folder_path):
        continue

    print(f"\nProcessing: {folder_name}")
    label_map[str(label_id)] = {'student_id': folder_name, 'name': folder_name}
    count = 0

    for photo_file in sorted(os.listdir(folder_path)):
        img_path = os.path.join(folder_path, photo_file)
        img = cv2.imread(img_path)
        if img is None:
            continue

        # Resize dulu kalau terlalu besar (maks 800px)
        h, w = img.shape[:2]
        if max(h, w) > 800:
            scale = 800 / max(h, w)
            img = cv2.resize(img, (int(w * scale), int(h * scale)))

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        # Perbaiki kontras
        gray = cv2.equalizeHist(gray)

        hasil = detect_wajah(gray)

        if hasil is not None:
            x, y, w, h = hasil
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (150, 150))
            faces.append(face)
            labels.append(label_id)
            count += 1
            print(f"  OK: {photo_file}")
        else:
            print(f"  Skip: {photo_file} (wajah tidak terdeteksi)")

    print(f"  Total valid: {count} foto")
    label_id += 1

if len(faces) == 0:
    print("Tidak ada foto valid!")
    exit()

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(labels))
recognizer.save('face_model.yml')

with open('label_names.json', 'w') as f:
    json.dump(label_map, f)

print(f"\nSelesai! Total {len(faces)} foto ditraining.")