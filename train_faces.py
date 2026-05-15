import cv2
import os
import numpy as np
import json
import torch
from facenet_pytorch import MTCNN, InceptionResnetV1
from PIL import Image

# MTCNN untuk deteksi wajah, InceptionResnetV1 untuk kenali wajah
mtcnn  = MTCNN(image_size=160, margin=20, min_face_size=40, keep_all=False)
resnet = InceptionResnetV1(pretrained='vggface2').eval()

hasil     = {}
label_id  = 0
photo_dir = 'photos'

for folder_name in sorted(os.listdir(photo_dir)):
    folder_path = os.path.join(photo_dir, folder_name)
    if not os.path.isdir(folder_path):
        continue

    print(f"\nProcessing: {folder_name}")
    semua_embedding = []

    for photo_file in sorted(os.listdir(folder_path)):
        img_path = os.path.join(folder_path, photo_file)

        # Buka gambar pakai PIL (bukan OpenCV)
        img = Image.open(img_path).convert('RGB')

        # MTCNN: deteksi dan crop wajah jadi tensor 160x160
        face_tensor = mtcnn(img)

        if face_tensor is not None:
            # Tambah dimensi batch, hitung embedding
            embedding = resnet(face_tensor.unsqueeze(0)).detach().numpy()[0]
            semua_embedding.append(embedding)
            print(f"  OK: {photo_file}")
        else:
            print(f"  Skip: {photo_file} (wajah tidak terdeteksi)")

    if len(semua_embedding) > 0:
        avg = np.mean(semua_embedding, axis=0)
        avg = avg / np.linalg.norm(avg)

        hasil[str(label_id)] = {
            'student_id': folder_name,
            'name':       folder_name,
            'embedding':  avg.tolist()
        }
        print(f"  Total valid: {len(semua_embedding)} foto")
        label_id += 1

with open('face_embeddings.json', 'w') as f:
    json.dump(hasil, f)

print(f"\nSelesai! {label_id} orang tersimpan.")