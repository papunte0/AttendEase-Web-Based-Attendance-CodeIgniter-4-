<?php
namespace App\Controllers;
use App\Models\AttendanceModel;
use App\Models\StudentModel;

class Api extends BaseController
{
    public function attendance()
    {
        $student_id = $this->request->getPost('student_id');
        $status     = $this->request->getPost('status') ?? 'HADIR';

        if (!$student_id) {
            return $this->response->setJSON(['status' => 'ERROR', 'message' => 'student_id kosong']);
        }

        $studentModel    = new StudentModel();
        $attendanceModel = new AttendanceModel();

        $student = $studentModel->where('student_id', $student_id)->first();
        if (!$student) {
            return $this->response->setJSON(['status' => 'ERROR', 'message' => 'Siswa tidak ditemukan']);
        }

        $today    = date('Y-m-d');
        $existing = $attendanceModel->where('student_id', $student_id)->where('date', $today)->first();
        if ($existing) {
            return $this->response->setJSON(['status' => 'ALREADY_EXISTS']);
        }

        $attendanceModel->save([
            'student_id' => $student_id,
            'name'       => $student['name'],
            'date'       => $today,
            'time'       => date('H:i:s'),
            'status'     => $status,
        ]);

        return $this->response->setJSON(['status' => 'SUCCESS', 'name' => $student['name']]);
    }
}