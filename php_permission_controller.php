<?php
// Controller untuk form izin
// Simpan di: CodeIgniter4/app/Controllers/Permission.php

namespace App\Controllers;

use App\Models\AttendanceModel;
use App\Models\StudentModel;

class Permission extends BaseController
{
    public function index()
    {
        return view('permission_form');
    }
    
    public function submit()
    {
        $student_id = $this->request->getPost('student_id');
        
        if (!$student_id) {
            return redirect()->back()->with('error', 'ID tidak boleh kosong');
        }
        
        $studentModel = new StudentModel();
        $attendanceModel = new AttendanceModel();
        
        // Cek siswa terdaftar
        $student = $studentModel->where('student_id', $student_id)->first();
        if (!$student) {
            return redirect()->back()->with('error', 'Siswa tidak terdaftar');
        }
        
        // Cek sudah absen hari ini
        $today = date('Y-m-d');
        $existing = $attendanceModel
            ->where('student_id', $student_id)
            ->where('date', $today)
            ->first();
        
        if ($existing) {
            return redirect()->back()->with('error', 'Sudah absen hari ini');
        }
        
        // Simpan izin
        $attendanceModel->insert([
            'student_id' => $student_id,
            'name' => $student['name'],
            'date' => $today,
            'time' => date('H:i:s'),
            'status' => 'IZIN'
        ]);
        
        return redirect()->to('/permission')->with('success', 'Izin berhasil');
    }
}
