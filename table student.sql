-- Tabel untuk menyimpan data siswa yang terdaftar
-- Hanya 3 siswa untuk testing
CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id VARCHAR(20),        -- ID unik untuk setiap siswa
    name VARCHAR(100),             -- Nama siswa
    face_photo VARCHAR(255),       -- Path foto wajah untuk YOLO
    face_encodings TEXT            -- JSON array face encodings (5 foto per orang)
);

-- Insert 3 siswa untuk testing (ganti dengan nama asli)
INSERT INTO students (student_id, name, face_photo, face_encodings) VALUES
('S001', 'Abyel Alexander', 'photos/S001/', '[]'),
('S002', 'Fadhlurrahman Alfarisi', 'photos/S002/', '[]'),
('S003', 'Muhammad Alfin Mulya', 'photos/S003/', '[]');