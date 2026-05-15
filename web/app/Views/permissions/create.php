<?= view('layout/header') ?>

<h4 class="w3-text-indigo"><i class="fas fa-paper-plane"></i> Ajukan Izin</h4>

<div class="w3-card w3-white w3-round-large w3-padding" style="max-width:500px">
  <form action="/permissions/store" method="post">
    <?= csrf_field() ?>
    <label>Siswa</label>
    <select name="student_id" class="w3-select w3-border w3-round w3-margin-bottom" required>
      <option value="">-- Pilih Siswa --</option>
      <?php foreach ($students as $s): ?>
      <option value="<?= $s['student_id'] ?>"><?= $s['name'] ?></option>
      <?php endforeach; ?>
    </select>
    <label>Tanggal Izin</label>
    <input type="date" name="date" class="w3-input w3-border w3-round w3-margin-bottom" required>
    <label>Alasan</label>
    <textarea name="reason" class="w3-input w3-border w3-round w3-margin-bottom"
              rows="4" placeholder="Tulis alasan izin..." required></textarea>
    <button type="submit" class="w3-button w3-indigo w3-round">Kirim</button>
    <a href="/permissions" class="w3-button w3-grey w3-round">Batal</a>
  </form>
</div>

<?= view('layout/footer') ?>