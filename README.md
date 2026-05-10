TAHAP 5 — Integrasi Python ↔ CodeIgniter 4
5.1 Ubah Target URL di Python
    // app_absensi.py
    ├── LAMA: url_api = "http://localhost/api/attendance.php"
    └── BARU: url_api = "http://localhost/facein/api/attendance"

5.2 Perbaiki ApiController.php (CI4)
    ├── Terima POST: student_id, name, status
    ├── Gunakan Prepared Statement via AttendanceModel
    ├── Cek duplikat per hari
    └── Return JSON response:
        ├── {"status": "SUCCESS"}
        └── {"status": "ALREADY_EXISTS"}

5.3 Perbaiki Python agar baca JSON response
    // app_absensi.py
    ├── LAMA: if "SUCCESS" in r.text
    └── BARU: 
        data = r.json()
        if data["status"] in ["SUCCESS", "ALREADY_EXISTS"]:

5.4 Endpoint GET /api/students (Opsional)
    └── Python bisa ambil data wajah langsung dari web
        tanpa perlu koneksi database langsung

TAHAP 6 — Testing & Finishing
6.1 Testing Fungsional
    ├── Login/logout admin
    ├── CRUD data siswa
    ├── Absensi masuk dari Python → muncul di web real-time
    ├── Filter riwayat absensi by tanggal
    └── Export PDF laporan

6.2 Security Checklist
    ├── ✅ Prepared statement di semua query
    ├── ✅ Session auth di semua halaman
    ├── ✅ CSRF token di semua form
    ├── ✅ Password di-hash dengan password_hash()
    └── ✅ Validasi input di Controller

6.3 Finishing & Polish
    ├── Favicon + logo sistem
    ├── Responsive mobile (Bootstrap grid)
    ├── Pesan error & sukses (flash message CI4)
    └── Dokumentasi singkat (README.md)