<?= view('layout/header') ?>

<h4 class="w3-text-indigo"><i class="fas fa-user-edit"></i> Edit Siswa</h4>

<div class="w3-card w3-white w3-round-large w3-padding" style="max-width:500px">
  <form action="/students/update/<?= $student['id'] ?>" method="post">
    <?= csrf_field() ?>
    <label>ID Siswa</label>
    <input type="text" name="student_id" class="w3-input w3-border w3-round w3-margin-bottom"
           value="<?= $student['student_id'] ?>" required>
    <label>Nama Lengkap</label>
    <input type="text" name="name" class="w3-input w3-border w3-round w3-margin-bottom"
           value="<?= $student['name'] ?>" required>
    <button type="submit" class="w3-button w3-indigo w3-round">Update</button>
    <a href="/students" class="w3-button w3-grey w3-round">Batal</a>
  </form>
</div>

<?= view('layout/footer') ?>