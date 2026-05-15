<?= view('layout/header') ?>

<div class="w3-row w3-margin-bottom">
  <div class="w3-half"><h4 class="w3-text-indigo"><i class="fas fa-clipboard-list"></i> Data Absensi</h4></div>
  <div class="w3-half w3-right-align">
    <a href="/attendance/create" class="w3-button w3-indigo w3-round">+ Tambah Manual</a>
  </div>
</div>

<form method="get" class="w3-margin-bottom">
  <input type="date" name="date" class="w3-input w3-border w3-round" style="width:200px;display:inline-block"
         value="<?= $tanggal ?>">
  <button type="submit" class="w3-button w3-indigo w3-round">Filter</button>
</form>

<div class="w3-card w3-white w3-round-large w3-padding">
  <table class="w3-table w3-striped w3-bordered w3-hoverable">
    <thead><tr class="w3-indigo">
      <th>#</th><th>ID Siswa</th><th>Nama</th><th>Tanggal</th><th>Waktu</th><th>Status</th><th>Aksi</th>
    </tr></thead>
    <tbody>
      <?php if (empty($absensi)): ?>
        <tr><td colspan="7" class="w3-center w3-text-grey">Tidak ada data untuk tanggal ini</td></tr>
      <?php else: ?>
        <?php foreach ($absensi as $i => $a): ?>
        <tr>
          <td><?= $i + 1 ?></td>
          <td><?= $a['student_id'] ?></td>
          <td><?= $a['name'] ?></td>
          <td><?= $a['date'] ?></td>
          <td><?= $a['status'] == 'IZIN' ? '-' : $a['time'] ?></td>
          <td>
            <?php if ($a['status'] == 'HADIR'): ?>
              <span class="w3-tag w3-green w3-round">HADIR</span>
            <?php elseif ($a['status'] == 'IZIN'): ?>
              <span class="w3-tag w3-orange w3-round">IZIN</span>
            <?php else: ?>
              <span class="w3-tag w3-red w3-round">TANPA KETERANGAN</span>
            <?php endif; ?>
          </td>
          <td>
            <a href="/attendance/edit/<?= $a['id'] ?>" class="w3-button w3-small w3-orange w3-round">Edit</a>
            <a href="/attendance/delete/<?= $a['id'] ?>" class="w3-button w3-small w3-red w3-round"
               onclick="return confirm('Hapus?')">Hapus</a>
          </td>
        </tr>
        <?php endforeach; ?>
      <?php endif; ?>
    </tbody>
  </table>
</div>

<?= view('layout/footer') ?>