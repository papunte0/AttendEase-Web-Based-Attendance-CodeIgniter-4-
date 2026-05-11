# Cara Upload Foto Wajah

Sistem butuh 5 foto per orang agar bisa deteksi wajah dari berbagai sudut.

## Struktur Folder

```
AttendEase-Cogi4/
├── photos/
│   ├── S001/              # Folder untuk Contoh Siswa 1
│   │   ├── depan.jpg
│   │   ├── kanan.jpg
│   │   ├── kiri.jpg
│   │   ├── serong_kanan.jpg
│   │   └── serong_kiri.jpg
│   ├── S002/              # Folder untuk Contoh Siswa 2
│   │   └── (5 foto)
│   └── S003/              # Folder untuk Contoh Siswa 3
│       └── (5 foto)
```

## Cara Buat Folder

### Windows (CMD/PowerShell)
```bash
mkdir photos
mkdir photos\S001
mkdir photos\S002
mkdir photos\S003
```

### Manual
1. Buka folder `AttendEase-Cogi4`
2. Klik kanan → New Folder → beri nama `photos`
3. Masuk ke folder `photos`
4. Buat folder: `S001`, `S002`, `S003`

## Syarat Foto

### Posisi Wajah
1. **depan.jpg** - Wajah menghadap kamera langsung
2. **kanan.jpg** - Wajah menghadap ke kanan (90 derajat)
3. **kiri.jpg** - Wajah menghadap ke kiri (90 derajat)
4. **serong_kanan.jpg** - Wajah menghadap serong kanan (45 derajat)
5. **serong_kiri.jpg** - Wajah menghadap serong kiri (45 derajat)

### Kualitas Foto
- Pencahayaan terang dan jelas
- Wajah terlihat penuh (tidak terpotong)
- Tidak ada kacamata/masker (atau minimal wajah masih terlihat)
- Background bersih (tidak terlalu ramai)
- Format: JPG atau PNG
- Ukuran: minimal 200x200 pixel

### Yang Harus Dihindari
- Foto gelap/kurang cahaya
- Wajah tertutup (masker, kacamata hitam, topi)
- Foto jarak terlalu jauh
- Wajah terpotong
- Efek blur

## Cara Register ke Database

### Step 1: Upload Foto
- Copy 5 foto ke folder masing-masing (S001, S002, S003)
- Pastikan nama file sesuai: `depan.jpg`, `kanan.jpg`, dll

### Step 2: Install face_recognition
```bash
pip install face_recognition
```

### Step 3: Jalankan Register Script
```bash
python register_faces.py
```

Script akan:
- Membaca 5 foto per orang
- Generate face encoding (128-dimension vector)
- Simpan encoding ke database MySQL

### Step 4: Cek Database
Buka phpMyAdmin → tabel `students` → kolom `face_encodings`
Harus berisi JSON array dengan 15 encoding (5 foto × 3 orang)

## Troubleshooting

### Error: Folder tidak ada
```
Folder tidak ada: photos/S001/
```
Solusi: Buat folder `photos/S001/` dulu

### Error: Wajah tidak terdeteksi
```
Wajah tidak terdeteksi di: depan.jpg
```
Solusi: 
- Cek foto, pastikan wajah terlihat jelas
- Ganti foto dengan yang lebih baik

### Error: Tidak ada encoding yang berhasil
```
Error: Tidak ada encoding yang berhasil dibuat
```
Solusi: Semua foto gagal deteksi. Perbaiki kualitas foto.

## Setelah Selesai

Jalankan sistem absensi:
```bash
python app_absensi.py
```

Sekarang sistem hanya akan absen jika wajah yang terdeteksi **cocok** dengan salah satu dari 15 encoding di database. Orang lain akan diabaikan!
