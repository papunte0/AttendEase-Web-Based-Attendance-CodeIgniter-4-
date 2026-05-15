<?php
namespace App\Controllers;
use App\Models\AttendanceModel;
use App\Models\StudentModel;

class Attendance extends BaseController
{
    public function index()
    {
        $model = new AttendanceModel();
        $tanggal = $this->request->getGet('date') ?? date('Y-m-d');
        $absensi = $model->where('date', $tanggal)->findAll();
        return view('attendance/index', ['absensi' => $absensi, 'tanggal' => $tanggal]);
    }

    public function create()
    {
        $studentModel = new StudentModel();
        return view('attendance/create', ['students' => $studentModel->findAll()]);
    }

    public function store()
    {
        $model = new AttendanceModel();
        $studentModel = new StudentModel();

        $student_id = $this->request->getPost('student_id');
        $student    = $studentModel->where('student_id', $student_id)->first();

        $model->save([
            'student_id' => $student_id,
            'name'       => $student['name'],
            'date'       => $this->request->getPost('date'),
            'time'       => date('H:i:s'),
            'status'     => $this->request->getPost('status'),
        ]);
        return redirect()->to('/attendance');
    }

    public function edit($id)
    {
        $model = new AttendanceModel();
        return view('attendance/edit', ['absen' => $model->find($id)]);
    }

    public function update($id)
    {
        $model = new AttendanceModel();
        $model->update($id, [
            'status' => $this->request->getPost('status'),
        ]);
        return redirect()->to('/attendance');
    }

    public function delete($id)
    {
        $model = new AttendanceModel();
        $model->delete($id);
        return redirect()->to('/attendance');
    }
}