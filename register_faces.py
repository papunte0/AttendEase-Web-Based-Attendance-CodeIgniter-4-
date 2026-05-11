# Script untuk register wajah dari foto ke database
# Butuh 5 foto per orang: depan, kanan, kiri, serong_kanan, serong_kiri

from deepface import DeepFace
import mysql.connector
import json
import os

# Koneksi database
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

# Ambil semua siswa dari database
cursor.execute("SELECT student_id, name, face_photo FROM students")
siswa_list = cursor.fetchall()

print(f"Ada {len(siswa_list)} siswa terdaftar")

# Daftar nama foto yang harus ada
photo_names = ['depan.jpg', 'kanan.jpg', 'kiri.jpg', 'serong_kanan.jpg', 'serong_kiri.jpg']

# Loop setiap siswa
for student_id, name, face_photo in siswa_list:
    print(f"\nProcessing: {name} (ID: {student_id})")
    
    # Path folder foto
    folder_path = face_photo  # Contoh: photos/S001/
    
    if not os.path.exists(folder_path):
        print(f"  Folder tidak ada: {folder_path}")
        print(f"  Buat folder dulu: {folder_path}")
        continue
    
    # Cek semua foto
    all_encodings = []
    missing_photos = []
    
    for photo_name in photo_names:
        photo_path = os.path.join(folder_path, photo_name)
        
        if not os.path.exists(photo_path):
            missing_photos.append(photo_name)
            print(f"  Foto tidak ada: {photo_name}")
            continue
        
        # Load foto dan generate encoding dengan DeepFace
        try:
            # DeepFace represent untuk generate embedding
            embedding = DeepFace.represent(
                img_path=photo_path,
                model_name='VGG-Face',
                enforce_detection=False
            )
            
            if len(embedding) == 0:
                print(f"  Wajah tidak terdeteksi di: {photo_name}")
                continue
            
            # Ambil embedding pertama
            encoding = embedding[0]['embedding']
            all_encodings.append(encoding)
            print(f"  Berhasil: {photo_name}")
            
        except Exception as e:
            print(f"  Error processing {photo_name}: {e}")
    
    if len(missing_photos) > 0:
        print(f"  Warning: {len(missing_photos)} foto tidak ada")
    
    if len(all_encodings) == 0:
        print(f"  Error: Tidak ada encoding yang berhasil dibuat")
        continue
    
    # Simpan encoding ke database sebagai JSON
    encodings_json = json.dumps(all_encodings)
    
    # Update database
    cursor.execute(
        "UPDATE students SET face_encodings = %s WHERE student_id = %s",
        (encodings_json, student_id)
    )
    db.commit()
    
    print(f"  Berhasil simpan {len(all_encodings)} encoding ke database")

print("\nSelesai!")
db.close()
