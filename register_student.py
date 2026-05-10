import face_recognition
import mysql.connector
import json
import numpy as np

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="class_attendance",
    port=3307
)
cursor = db.cursor()

image = face_recognition.load_image_file("foto_paris.jpg")


encodings = face_recognition.face_encodings(image)

if len(encodings) == 0:
    print("❌ Wajah tidak terdeteksi, ganti foto!")
else:
    encoding = encodings[0]  
    
    
    encoding_json = json.dumps(encoding.tolist())
    
    
    cursor.execute(
        "INSERT INTO students (student_id, name, face_encoding) VALUES (%s, %s, %s)",
        ("S001", "Paris", encoding_json)
    )
    db.commit()
    print(f"✅ Berhasil daftarkan Paris!")
    print(f"Preview encoding (5 angka pertama): {encoding[:5]}")

db.close()