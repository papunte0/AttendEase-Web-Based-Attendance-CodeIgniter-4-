CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    name VARCHAR(100),
    date DATE,
    time TIME,
    status ENUM('HADIR','TELAT','TIDAK HADIR')
);
