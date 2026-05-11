# Sistem Absensi Wajah Sederhana

Deteksi wajah dengan YOLO + database dengan CodeIgniter 4.

## Fitur

- Deteksi wajah dengan YOLO (akurat)
- 3 status: HADIR, IZIN, TANPA KETERANGAN
- Hanya 3 siswa untuk testing
- Kamera bersih (tanpa kotak/garis)
- Form web untuk izin

## Struktur File

```
AttendEase-Cogi4/
├── app_absensi.py              # Python: Deteksi wajah
├── requirements.txt           # Python dependencies
├── table attendance .sql      # SQL: Tabel attendance
├── table student.sql          # SQL: Tabel students
├── php_api_attendance.php     # PHP: API controller
├── php_models.php             # PHP: AttendanceModel
├── php_student_model.php      # PHP: StudentModel
├── php_permission_controller.php  # PHP: Permission controller
└── php_permission_view.php    # PHP: Form izin
```

## Cara Install

### 1. Install Python

```bash
pip install -r requirements.txt
```

### 2. Setup Database

Buka phpMyAdmin:

1. Buat database: `class_attendance`
2. Import `table student.sql`
3. Import `table attendance .sql`
4. Edit nama siswa di `table student.sql`

### 3. Setup CodeIgniter 4

```bash
composer create-project codeigniter4/appstarter facein
```

Copy file PHP ke folder CI4:

- `php_api_attendance.php` → `facein/app/Controllers/Api.php`
- `php_models.php` → `facein/app/Models/AttendanceModel.php`
- `php_student_model.php` → `facein/app/Models/StudentModel.php`
- `php_permission_controller.php` → `facein/app/Controllers/Permission.php`
- `php_permission_view.php` → `facein/app/Views/permission_form.php`

Setup routes di `facein/app/Config/Routes.php`:
```php
$routes->post('api/attendance', 'Api::attendance');
$routes->get('permission', 'Permission::index');
$routes->post('permission/submit', 'Permission::submit');
```

Setup database di `facein/.env`:
```env
database.default.hostname = localhost
database.default.database = class_attendance
database.default.username = root
database.default.password = 
database.default.port = 3307
```

### 4. Jalankan

Jalankan CI4:
```bash
cd facein
php spark serve
```

Edit `app_absensi.py` line 30:
```python
url_api = "http://localhost:8080/api/attendance"
```

Jalankan Python:
```bash
python app_absensi.py
```

## Cara Pakai

### Absensi (HADIR)
1. Jalankan `python app_absensi.py`
2. Wajah terdeteksi → otomatis HADIR
3. Tekan ESC untuk keluar

### Izin (IZIN)
1. Buka: `http://localhost:8080/permission`
2. Masukkan ID siswa
3. Klik "Kirim Izin"

### Tanpa Keterangan
- Default jika tidak hadir dan tidak izin

## Catatan

- YOLO download otomatis saat pertama kali jalan
- Hanya 3 siswa yang terdaftar
- Setiap siswa absen sekali per hari

