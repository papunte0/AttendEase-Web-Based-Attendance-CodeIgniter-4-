CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id VARCHAR(20),
    name VARCHAR(100),
    face_encoding TEXT
);

INSERT INTO students (student_id, name, face_encoding)
VALUES ('S001', 'Alek', '[0.12,0.44,0.55]');