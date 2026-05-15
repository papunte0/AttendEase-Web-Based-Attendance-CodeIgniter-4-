<?php
namespace App\Controllers;
use App\Models\AttendanceModel;
use App\Models\StudentModel;

class Dashboard extends BaseController
{
    public function index()
    {
        $attendanceModel = new AttendanceModel();
        $studentModel    = new StudentModel();
        $today = date('Y-m-d');

        $hadir           = $attendanceModel->where('date', $today)->where('status', 'HADIR')->countAllResults();
        $izin            = $attendanceModel->where('date', $today)->where('status', 'IZIN')->countAllResults();
        $total           = $studentModel->countAll();
        $tanpa_ket       = $total - $hadir - $izin;
        $absensi_hari_ini = $attendanceModel->where('date', $today)->findAll();

        return view('dashboard/index', [
            'hadir'           => $hadir,
            'izin'            => $izin,
            'tanpa_ket'       => $tanpa_ket,
            'absensi_hari_ini' => $absensi_hari_ini,
            'today'           => $today
        ]);
    }
}