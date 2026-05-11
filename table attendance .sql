-- Tabel untuk menyimpan data kehadiran
-- Status ada 3: HADIR, IZIN, TANPA KETERANGAN
CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),           -- ID siswa
    name VARCHAR(100),                 -- Nama siswa
    date DATE,                         -- Tanggal absen
    time TIME,                         -- Waktu absen
    status ENUM('HADIR','IZIN','TANPA KETERANGAN')  -- Status kehadiran
);
