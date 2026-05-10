import cv2
import face_recognition
import numpy as np
import mysql.connector
import requests
from datetime import datetime
import time
import json

print("=" * 60)
print("SISTEM ABSENSI WAJAH - VERSI PERBAIKAN")
print("=" * 60)

# --- KONEKSI DATABASE ---
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="class_attendance",
        port=3307
    )
    cursor = db.cursor()
    print("✓ Koneksi Database Berhasil!")
except Exception as e:
    print(f"✗ Gagal koneksi database: {e}")
    exit()

# --- AMBIL DATA WAJAH ---
print("\nMemuat data wajah dari database...")
cursor.execute("SELECT student_id, name, face_encoding FROM students")
rows = cursor.fetchall()

known_ids = []
known_names = []
known_faces = []

for row in rows:
    known_ids.append(row[0])
    known_names.append(row[1])
    # Pastikan encoding di-load sebagai float64 dan diubah ke array numpy
    try:
        known_faces.append(np.array(json.loads(row[2]), dtype=np.float64))
    except Exception as e:
        print(f"Warning: Gagal load encoding untuk {row[1]}: {e}")
        pass

print(f"✓ Berhasil memuat {len(known_faces)} data wajah")

def get_status():
    """Menentukan status kehadiran berdasarkan waktu"""
    now = datetime.now().time()
    # Definisi waktu
    start_morning = datetime.strptime("06:00", "%H:%M").time()
    end_morning = datetime.strptime("08:30", "%H:%M").time()
    start_late = datetime.strptime("08:31", "%H:%M").time()
    end_late = datetime.strptime("09:00", "%H:%M").time()
    
    if start_morning <= now <= end_morning:
        return "HADIR"
    elif start_late <= now <= end_late:
        return "TELAT"
    return "TIDAK HADIR"

# ==============================================================
# PERBAIKAN 1: Inisialisasi Kamera dengan Konfigurasi Optimal
# ==============================================================
print("\n" + "=" * 60)
print("MENGINISIALISASI KAMERA...")
print("=" * 60)

# Coba buka kamera dengan berbagai metode
cap = None
camera_methods = [
    (0, cv2.CAP_DSHOW),  # Windows DirectShow
    (0, cv2.CAP_ANY),    # Auto detect
    (0, None),           # Default
]

for idx, method in camera_methods:
    try:
        if method is None:
            cap = cv2.VideoCapture(idx)
        else:
            cap = cv2.VideoCapture(idx, method)
        
        if cap.isOpened():
            print(f"✓ Kamera berhasil dibuka dengan metode: {method}")
            break
        else:
            cap.release()
            cap = None
    except:
        continue

if cap is None or not cap.isOpened():
    print("✗ GAGAL: Tidak dapat membuka kamera.")
    print("Pastikan:")
    print("  1. Kamera terhubung dengan benar")
    print("  2. Tidak ada aplikasi lain yang menggunakan kamera")
    print("  3. Driver kamera sudah terinstall")
    exit()

# Set resolusi kamera
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)

# Cek resolusi aktual
actual_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
actual_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
print(f"Resolusi kamera: {int(actual_width)}x{int(actual_height)}")

# ==============================================================
# PERBAIKAN 2: Warm-up Kamera (Sangat Penting!)
# ==============================================================
print("\nMelakukan warm-up kamera (menunggu kamera stabil)...")
warmup_frames = 10
for i in range(warmup_frames):
    ret, frame = cap.read()
    if ret:
        print(f"  Warm-up frame {i+1}/{warmup_frames}... OK")
    time.sleep(0.1)  # Delay 100ms antar frame

print("✓ Kamera siap digunakan!")

sudah_absen_sesi_ini = set()

# Counter untuk optimasi - tidak perlu proses setiap frame
frame_counter = 0
process_every_n_frames = 3  # Proses setiap 3 frame saja

print("\n" + "=" * 60)
print("SISTEM ABSENSI BERJALAN")
print("Tekan ESC untuk keluar")
print("=" * 60 + "\n")

while True:
    ret, frame = cap.read()
    
    # ==============================================================
    # PERBAIKAN 3: Validasi Frame yang Sangat Ketat
    # ==============================================================
    if not ret:
        print("Warning: Gagal membaca frame dari kamera (ret=False)")
        continue
    
    if frame is None:
        print("Warning: Frame adalah None")
        continue
    
    # Validasi shape frame
    if len(frame.shape) != 3:
        print(f"Warning: Frame shape tidak valid: {frame.shape}")
        continue
    
    if frame.shape[2] != 3:
        print(f"Warning: Frame bukan BGR (channels={frame.shape[2]})")
        continue
    
    # Validasi dtype
    if frame.dtype != np.uint8:
        print(f"Warning: Frame dtype bukan uint8: {frame.dtype}")
        frame = frame.astype(np.uint8)
    
    # Validasi apakah frame kosong atau rusak
    if frame.size == 0 or np.all(frame == 0):
        print("Warning: Frame kosong atau rusak")
        continue
    
    # ==============================================================
    # PERBAIKAN 4: Optimasi - Proses Setiap N Frame
    # ==============================================================
    frame_counter += 1
    
    # Hanya proses deteksi wajah setiap N frame untuk performa
    if frame_counter % process_every_n_frames != 0:
        cv2.imshow("Sistem Absensi Wajah", frame)
        if cv2.waitKey(1) == 27:  # ESC
            break
        continue
    
    # ==============================================================
    # PERBAIKAN 5: Proses Frame dengan Konversi yang Benar
    # ==============================================================
    try:
        # Step 1: Resize untuk performa (1/4 ukuran)
        # Gunakan interpolasi INTER_LINEAR untuk hasil lebih baik
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25, 
                                interpolation=cv2.INTER_LINEAR)
        
        # Validasi hasil resize
        if small_frame is None or small_frame.size == 0:
            print("Warning: Resize gagal")
            continue
        
        # Step 2: Konversi BGR ke RGB dengan cv2.cvtColor (lebih aman)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
        # Step 3: Pastikan array kontigu dan tipe data uint8
        # Ini adalah kunci utama mengatasi error "Unsupported image type"
        rgb_small_frame = np.ascontiguousarray(rgb_small_frame, dtype=np.uint8)
        
        # Validasi final sebelum face_recognition
        if rgb_small_frame.dtype != np.uint8:
            print(f"Error: dtype masih {rgb_small_frame.dtype} setelah konversi")
            continue
        
        if not rgb_small_frame.flags['C_CONTIGUOUS']:
            print("Error: Array tidak contiguous")
            continue
        
        # ==============================================================
        # PERBAIKAN 6: Deteksi Wajah dengan Error Handling
        # ==============================================================
        # Deteksi lokasi wajah dengan model HOG (lebih cepat)
        face_locations = face_recognition.face_locations(rgb_small_frame, 
                                                         model="hog")
        
        # Hanya proses encoding jika ada wajah yang terdeteksi
        if len(face_locations) > 0:
            print(f"Terdeteksi {len(face_locations)} wajah")
            
            # Generate encodings untuk wajah yang terdeteksi
            face_encodings = face_recognition.face_encodings(rgb_small_frame, 
                                                            face_locations)
            
            for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
                # Bandingkan wajah dengan database
                matches = face_recognition.compare_faces(known_faces, 
                                                        face_encoding, 
                                                        tolerance=0.4)
                name = "UNKNOWN"
                student_id = None
                
                # Cari yang paling cocok
                if True in matches:
                    # Hitung jarak untuk semua wajah yang cocok
                    face_distances = face_recognition.face_distance(known_faces, 
                                                                    face_encoding)
                    best_match_index = np.argmin(face_distances)
                    
                    # Pastikan ini memang match
                    if matches[best_match_index]:
                        name = known_names[best_match_index]
                        student_id = known_ids[best_match_index]
                        print(f"  → Wajah dikenali: {name} (ID: {student_id})")
                        
                        # Kirim ke API PHP jika belum absen di sesi ini
                        if student_id not in sudah_absen_sesi_ini:
                            status = get_status()
                            payload = {
                                "student_id": str(student_id),
                                "name": name,
                                "status": status
                            }
                            try:
                                url_api = "http://localhost/facein/public/api/attendance.php"
                                r = requests.post(url_api, data=payload, timeout=2)
                                print(f"  → API Response: {r.text.strip()}")
                                
                                # Berhasil masuk atau sudah ada sebelumnya di DB
                                if "SUCCESS" in r.text or "ALREADY_EXISTS" in r.text:
                                    sudah_absen_sesi_ini.add(student_id)
                                    print(f"  → {name} berhasil diabsen dengan status: {status}")
                            except Exception as api_err:
                                print(f"  → Gagal kirim API: {api_err}")
                
                # ==============================================================
                # PERBAIKAN 7: Gambar Kotak & Label dengan Skala yang Benar
                # ==============================================================
                # Kalikan dengan 4 karena kita resize dengan fx=0.25
                scale_factor = 4
                top_scaled = top * scale_factor
                right_scaled = right * scale_factor
                bottom_scaled = bottom * scale_factor
                left_scaled = left * scale_factor
                
                # Warna: Hijau untuk dikenal, Merah untuk tidak dikenal
                color = (0, 255, 0) if name != "UNKNOWN" else (0, 0, 255)
                
                # Gambar kotak di sekitar wajah
                cv2.rectangle(frame, 
                            (left_scaled, top_scaled), 
                            (right_scaled, bottom_scaled), 
                            color, 2)
                
                # Gambar background untuk text
                cv2.rectangle(frame, 
                            (left_scaled, bottom_scaled - 35), 
                            (right_scaled, bottom_scaled), 
                            color, cv2.FILLED)
                
                # Tulis nama
                cv2.putText(frame, name, 
                           (left_scaled + 6, bottom_scaled - 6), 
                           cv2.FONT_HERSHEY_DUPLEX, 0.6, 
                           (255, 255, 255), 1)

    except Exception as e:
        print(f"Error processing frame: {e}")
        import traceback
        traceback.print_exc()
        continue

    # Tampilkan hasil
    cv2.imshow("Sistem Absensi Wajah", frame)
    
    # Tekan ESC (kode 27) untuk keluar
    if cv2.waitKey(1) == 27:
        print("\nESC ditekan. Keluar dari sistem...")
        break

# ==============================================================
# CLEANUP: Bersihkan Resource
# ==============================================================
print("\nMembersihkan resource...")
cap.release()
cv2.destroyAllWindows()
db.close()
print("✓ Selesai. Terima kasih!")
