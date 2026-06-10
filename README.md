# AttendEase

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![CodeIgniter](https://img.shields.io/badge/CodeIgniter-4.x-EE4326?style=flat-square&logo=codeigniter&logoColor=white)](https://codeigniter.com)
[![License](https://img.shields.io/badge/License-MIT-c4922a?style=flat-square)](web/LICENSE)

AttendEase adalah sistem absensi otomatis berbasis pengenalan wajah (face recognition) real-time yang mengintegrasikan pemrosesan komputer vision berbasis Python dengan dasbor web berbasis CodeIgniter 4.

## Mengapa AttendEase Berbeda dengan Absensi Otomatis Lainnya?

Sebagian besar sistem absensi otomatis gratis di luar sana menggunakan metode deteksi wajah tradisional seperti Haar Cascade yang digabungkan dengan algoritma ekstraksi fitur klasik seperti LBPH (Local Binary Patterns Histograms). Metode tersebut sangat rentan terhadap perubahan pencahayaan, posisi wajah (rotasi), ekspresi, atau penggunaan aksesoris seperti kacamata.

AttendEase berbeda karena mengadopsi pendekatan modern:
1. **Deep Learning Embeddings**: Menggunakan arsitektur MTCNN untuk lokalisasi wajah yang presisi dan model InceptionResnetV1 (pretrained pada VGGFace2) untuk menghasilkan representasi vektor (embeddings) 512-dimensi yang unik untuk setiap wajah.
2. **Arsitektur Hibrida (Hybrid Architecture)**: Memisahkan modul computer vision (Python) di sisi klien/kamera edge dengan modul penyimpanan data dan visualisasi (PHP CodeIgniter 4). Komunikasi dilakukan secara dinamis melalui REST API.
3. **Efisiensi Pemrosesan**: Memanfaatkan teknik frame-skipping (hanya memproses setiap 5 frame untuk pendeteksian wajah) sehingga mengurangi beban kerja CPU secara signifikan tanpa mengurangi pengalaman pengguna saat absensi secara real-time.

## Keunggulan Utama

- **Akurasi Tinggi**: Klasifikasi wajah berbasis Cosine Similarity dengan ambang batas (threshold) yang dapat disesuaikan menghasilkan tingkat akurasi tinggi dan meminimalkan kesalahan identifikasi (false positives).
- **Sistem Perizinan Terintegrasi**: Dasbor web CodeIgniter 4 tidak hanya menampilkan log absensi, tetapi juga menyediakan modul pengajuan izin. Ketika izin disetujui oleh admin, status absensi siswa pada hari tersebut otomatis diperbarui menjadi "IZIN".
- **Skalabilitas Database**: Mendukung integrasi multi-port database MySQL (3306/3307) untuk kemudahan deployment lokal di berbagai lingkungan server (seperti XAMPP atau Laragon).
- **Keamanan Data Wajah**: Gambar asli wajah siswa disimpan secara lokal dan hanya diproses sekali untuk menghasilkan file embedding terenkripsi berukuran kecil (JSON). Foto wajah asli dan berkas embedding tersebut diatur agar tidak diunggah ke publik (.gitignore).

## Bagus untuk Apa?

Sistem ini sangat ideal untuk diimplementasikan pada beberapa skenario berikut:
- **Institusi Pendidikan / Sekolah**: Mencegah kecurangan absensi tradisional (seperti titip absen atau pemalsuan tanda tangan) dengan validasi biometrik wajah siswa yang cepat saat memasuki kelas.
- **Perkantoran / Startup**: Solusi absensi karyawan mandiri yang hemat biaya tanpa memerlukan pembelian mesin fingerprint atau face detector eksternal yang mahal. Cukup menggunakan komputer kantor dan kamera webcam bawaan atau USB.
- **Proyek Pembelajaran & Riset**: Contoh implementasi praktis yang bagus untuk menghubungkan aplikasi berbasis Computer Vision (AI/Python) dengan sistem informasi web terstruktur (PHP/MVC).

## Prasyarat Sistem

Sebelum menjalankan program ini, pastikan sistem Anda telah memenuhi prasyarat berikut:

### Klien Python (Pemrosesan Wajah)
- Python 3.8 ke atas
- PyTorch (disarankan yang mendukung CPU/CUDA)
- OpenCV Python
- Requests (untuk interaksi REST API)
- MySQL Connector Python
- Pillow (untuk manipulasi gambar PIL)
- Facenet PyTorch

### Server Web (Dashboard & API)
- PHP 8.1 ke atas
- Extension PHP yang aktif: `intl`, `mbstring`, `mysqli`, `curl`
- Composer (untuk manajemen library PHP)
- MySQL Database Server (melalui XAMPP, Laragon, atau layanan MySQL mandiri)

## Panduan Instalasi dan Penggunaan

### 1. Kloning Repositori
Silakan kloning repositori ini ke komputer lokal Anda:
```bash
git clone https://github.com/papunte0/AttendEase-Cogi4.git
cd AttendEase-Cogi4
```

### 2. Setup Database MySQL
- Jalankan server MySQL Anda.
- Buat database baru dengan nama `class_attendance`.
- Impor struktur tabel yang dibutuhkan. Pastikan Anda memiliki tabel `students`, `attendance`, dan `permissions`.

### 3. Setup Dashboard Web (CodeIgniter 4)
- Buka folder `web/` di terminal Anda.
- Salin berkas `env` menjadi `.env`:
  ```bash
  cp env .env
  ```
- Buka `.env` dan sesuaikan kredensial database Anda (hostname, database, username, password, dan port).
- Jalankan perintah instalasi dependency PHP menggunakan Composer:
  ```bash
  composer install
  ```
- Jalankan server lokal CodeIgniter 4:
  ```bash
  php spark serve
  ```
- Server web akan berjalan di `http://localhost:8080`.

### 4. Setup Klien Pengenal Wajah (Python)
- Kembali ke direktori root proyek.
- Instal pustaka Python yang diperlukan:
  ```bash
  pip install -r requirements.txt
  pip install torch facenet-pytorch Pillow
  ```

### 5. Pendaftaran Wajah Baru (Registrasi)
- Buat direktori bernama `photos` di root proyek jika belum ada.
- Di dalam folder `photos`, buat subfolder dengan nama sesuai ID Siswa (contoh: `S001`, `S002`, dst.).
- Masukkan beberapa foto wajah siswa bersangkutan ke dalam folder ID Siswa tersebut (ambil foto dari beberapa sudut seperti depan, kiri, kanan, serong kanan, dan serong kiri).
- Jalankan skrip training untuk memproses foto dan menghasilkan berkas representasi wajah `face_embeddings.json`:
  ```bash
  python train_faces.py
  ```

### 6. Menjalankan Absensi Otomatis
- Pastikan server web CodeIgniter 4 sudah berjalan di port 8080.
- Jalankan skrip absensi kamera utama:
  ```bash
  python app_absensi.py
  ```
- Arahkan wajah siswa ke depan kamera webcam. Sistem akan otomatis mendeteksi wajah, mengukur kemiripan dengan database embedding, melakukan konfirmasi, dan mengirim data absensi langsung ke API backend untuk disimpan ke database secara real-time.
- Tekan tombol `ESC` pada jendela kamera untuk menghentikan sistem absensi.
