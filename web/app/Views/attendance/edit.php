<?= view('layout/header') ?>

<h4 class="w3-text-indigo"><i class="fas fa-edit"></i> Edit Status Absensi</h4>

<div class="w3-card w3-white w3-round-large w3-padding" style="max-width:500px">
  <form action="/attendance/update/<?= $absen['id'] ?>" method="post">
    <?= csrf_field() ?>
    <label>Nama</label>
    <input type="text" class="w3-input w3-border w3-round w3-margin-bottom"
           value="<?= $absen['name'] ?>" disabled>
    <label>Tanggal</label>
    <input type="text" class="w3-input w3-border w3-round w3-margin-bottom"
           value="<?= $absen['date'] ?>" disabled>
    <label>Status</label>
    <select name="status" class="w3-select w3-border w3-round w3-margin-bottom" required>
      <option value="HADIR" <?= $absen['status']=='HADIR'?'selected':'' ?>>HADIR</option>
      <option value="IZIN" <?= $absen['status']=='IZIN'?'selected':'' ?>>IZIN</option>
      <option value="TANPA KETERANGAN" <?= $absen['status']=='TANPA KETERANGAN'?'selected':'' ?>>TANPA KETERANGAN</option>
    </select>
    <button type="submit" class="w3-button w3-indigo w3-round">Update</button>
    <a href="/attendance" class="w3-button w3-grey w3-round">Batal</a>
  </form>
</div>

<?= view('layout/footer') ?>