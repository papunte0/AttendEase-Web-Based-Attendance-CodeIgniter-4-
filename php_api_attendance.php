<?php
// API untuk absensi dari Python
// Simpan di: CodeIgniter4/app/Controllers/Api.php

namespace App\Controllers;

use CodeIgniter\RESTful\ResourceController;
use App\Models\AttendanceModel;
use App\Models\StudentModel;

class Api extends ResourceController
{
    public function attendance()
    {
        // Ambil data dari Python
        $student_id = $this->request->getPost('student_id');
        $name = $this->request->getPost('name');
        $status = $this->request->getPost('status');
        
        // Cek data lengkap
        if (!$student_id || !$name || !$status) {
            return $this->response->json(['status' => 'ERROR']);
        }
        
        // Load model
        $attendanceModel = new AttendanceModel();
        $studentModel = new StudentModel();
        
        // Cek siswa terdaftar
        $student = $studentModel->where('student_id', $student_id)->first();
        if (!$student) {
            return $this->response->json(['status' => 'ERROR']);
        }
        
        // Cek sudah absen hari ini
        $today = date('Y-m-d');
        $existing = $attendanceModel
            ->where('student_id', $student_id)
            ->where('date', $today)
            ->first();
        
        if ($existing) {
            return $this->response->json(['status' => 'ALREADY_EXISTS']);
        }
        
        // Simpan absensi
        $attendanceModel->insert([
            'student_id' => $student_id,
            'name' => $name,
            'date' => $today,
            'time' => date('H:i:s'),
            'status' => $status
        ]);
        
        return $this->response->json(['status' => 'SUCCESS']);
    }
}
