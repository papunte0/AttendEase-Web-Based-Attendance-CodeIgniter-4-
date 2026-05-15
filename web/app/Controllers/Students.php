<?php
namespace App\Controllers;
use App\Models\StudentModel;

class Students extends BaseController
{
    public function index()
    {
        $model = new StudentModel();
        return view('students/index', ['students' => $model->findAll()]);
    }

    public function create()
    {
        return view('students/create');
    }

    public function store()
    {
        $model = new StudentModel();

        // Hitung siswa yang ada, buat ID otomatis
        $total     = $model->countAll();
        $student_id = 'S' . str_pad($total + 1, 3, '0', STR_PAD_LEFT);

        $model->save([
            'student_id' => $student_id,
            'name'       => $this->request->getPost('name'),
        ]);

        return redirect()->to('/students');
    }

    public function edit($id)
    {
        $model = new StudentModel();
        return view('students/edit', ['student' => $model->find($id)]);
    }

    public function update($id)
    {
        $model = new StudentModel();
        $model->update($id, [
            'student_id' => $this->request->getPost('student_id'),
            'name'       => $this->request->getPost('name'),
        ]);
        return redirect()->to('/students');
    }

    public function delete($id)
    {
        $model = new StudentModel();
        $model->delete($id);
        return redirect()->to('/students');
    }
}