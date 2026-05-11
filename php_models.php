<?php
// Model attendance
// Simpan di: CodeIgniter4/app/Models/AttendanceModel.php

namespace App\Models;

use CodeIgniter\Model;

class AttendanceModel extends Model
{
    protected $table = 'attendance';
    protected $primaryKey = 'id';
    protected $allowedFields = ['student_id', 'name', 'date', 'time', 'status'];
}
