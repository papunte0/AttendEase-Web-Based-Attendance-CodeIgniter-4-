<?= view('layout/header') ?>

<h4 class="w3-text-indigo"><i class="fas fa-home"></i> Dashboard</h4>
<p class="w3-text-grey">Tanggal: <?= date('d F Y', strtotime($today)) ?></p>

<div class="w3-row-padding w3-margin-bottom">
  <div class="w3-third">
    <div class="w3-card w3-green w3-padding w3-round-large">
      <div class="w3-large w3-right"><i class="fas fa-check-circle fa-2x" style="opacity:0.4"></i></div>
      <h2 class="w3-margin-0"><?= $hadir ?></h2>
      <p>Hadir</p>
    </div>
  </div>
  <div class="w3-third">
    <div class="w3-card w3-orange w3-padding w3-round-large">
      <div class="w3-large w3-right"><i class="fas fa-file-alt fa-2x" style="opacity:0.4"></i></div>
      <h2 class="w3-margin-0"><?= $izin ?></h2>
      <p>Izin</p>
    </div>
  </div>
  <div class="w3-third">
    <div class="w3-card w3-red w3-padding w3-round-large">
      <div class="w3-large w3-right"><i class="fas fa-times-circle fa-2x" style="opacity:0.4"></i></div>
      <h2 class="w3-margin-0"><?= $tanpa_ket ?></h2>
      <p>Tanpa Keterangan</p>
    </div>
  </div>
</div>

<div class="w3-card w3-white w3-round-large w3-padding">
  <h5><i class="fas fa-list"></i> Absensi Hari Ini</h5>
  <table class="w3-table w3-striped w3-bordered w3-hoverable">
    <thead><tr class="w3-indigo">
      <th>ID Siswa</th><th>Nama</th><th>Waktu</th><th>Status</th>
    </tr></thead>
    <tbody>
      <?php if (empty($absensi_hari_ini)): ?>
        <tr><td colspan="4" class="w3-center w3-text-grey">Belum ada absensi hari ini</td></tr>
      <?php else: ?>
        <?php foreach ($absensi_hari_ini as $a): ?>
        <tr>
          <td><?= $a['student_id'] ?></td>
          <td><?= $a['name'] ?></td>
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
        </tr>
        <?php endforeach; ?>
      <?php endif; ?>
    </tbody>
  </table>
</div>

<?= view('layout/footer') ?>