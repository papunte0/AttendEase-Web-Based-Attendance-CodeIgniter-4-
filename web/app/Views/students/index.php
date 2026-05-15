<?= view('layout/header') ?>

<div class="w3-row w3-margin-bottom">
  <div class="w3-half"><h4 class="w3-text-indigo"><i class="fas fa-users"></i> Data Siswa</h4></div>
  <div class="w3-half w3-right-align">
    <a href="/students/create" class="w3-button w3-indigo w3-round">+ Tambah Siswa</a>
  </div>
</div>

<div class="w3-card w3-white w3-round-large w3-padding">
  <table class="w3-table w3-striped w3-bordered w3-hoverable">
    <thead><tr class="w3-indigo">
      <th>#</th><th>ID Siswa</th><th>Nama</th><th>Aksi</th>
    </tr></thead>
    <tbody>
      <?php foreach ($students as $i => $s): ?>
      <tr>
        <td><?= $i + 1 ?></td>
        <td><?= $s['student_id'] ?></td>
        <td><?= $s['name'] ?></td>
        <td>
          <a href="/students/edit/<?= $s['id'] ?>" class="w3-button w3-small w3-orange w3-round">Edit</a>
          <a href="/students/delete/<?= $s['id'] ?>" class="w3-button w3-small w3-red w3-round"
             onclick="return confirm('Hapus siswa ini?')">Hapus</a>
        </td>
      </tr>
      <?php endforeach; ?>
    </tbody>
  </table>
</div>

<?= view('layout/footer') ?>