<?php
// Model students
// Simpan di: CodeIgniter4/app/Models/StudentModel.php

namespace App\Models;

use CodeIgniter\Model;

class StudentModel extends Model
{
    protected $table = 'students';
    protected $primaryKey = 'id';
    protected $allowedFields = ['student_id', 'name', 'face_photo', 'face_encodings'];
}
