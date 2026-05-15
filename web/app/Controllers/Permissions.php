<?php
namespace App\Controllers;
use App\Models\PermissionModel;
use App\Models\StudentModel;
use App\Models\AttendanceModel;

class Permissions extends BaseController
{
    public function index()
    {
        $model = new PermissionModel();
        return view('permissions/index', ['permissions' => $model->findAll()]);
    }

    public function create()
    {
        $studentModel = new StudentModel();
        return view('permissions/create', ['students' => $studentModel->findAll()]);
    }

    public function store()
    {
        $model = new PermissionModel();
        $studentModel = new StudentModel();

        $student_id = $this->request->getPost('student_id');
        $student    = $studentModel->where('student_id', $student_id)->first();

        $model->save([
            'student_id' => $student_id,
            'name'       => $student['name'],
            'date'       => $this->request->getPost('date'),
            'reason'     => $this->request->getPost('reason'),
        ]);
        return redirect()->to('/permissions');
    }

    public function approve($id)
    {
        $permModel      = new PermissionModel();
        $attendanceModel = new AttendanceModel();

        $permission = $permModel->find($id);
        $permModel->update($id, ['approval_status' => 'APPROVED']);

        // Update atau buat record absensi jadi IZIN
        $existing = $attendanceModel
            ->where('student_id', $permission['student_id'])
            ->where('date', $permission['date'])
            ->first();

        if ($existing) {
            $attendanceModel->update($existing['id'], ['status' => 'IZIN']);
        } else {
            $attendanceModel->save([
                'student_id' => $permission['student_id'],
                'name'       => $permission['name'],
                'date'       => $permission['date'],
                'time'       => '00:00:00',
                'status'     => 'IZIN',
            ]);
        }

        return redirect()->to('/permissions');
    }

    public function reject($id)
    {
        $model = new PermissionModel();
        $model->update($id, ['approval_status' => 'REJECTED']);
        return redirect()->to('/permissions');
    }

    public function delete($id)
    {
        $model = new PermissionModel();
        $model->delete($id);
        return redirect()->to('/permissions');
    }
}