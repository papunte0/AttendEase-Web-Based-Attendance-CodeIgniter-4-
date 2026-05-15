<?= view('layout/header') ?>

<h4 class="w3-text-indigo"><i class="fas fa-user-plus"></i> Tambah Siswa</h4>

<div class="w3-card w3-white w3-round-large w3-padding" style="max-width:500px">
  <form action="/students/store" method="post">
    <?= csrf_field() ?>
    <label>Nama Lengkap</label>
    <input type="text" name="name" class="w3-input w3-border w3-round w3-margin-bottom"
           placeholder="Masukkan nama lengkap" required>

    <div class="w3-panel w3-pale-yellow w3-border w3-round w3-margin-bottom">
      <p><b>Catatan:</b> ID siswa akan otomatis dibuat oleh sistem.</p>
      <p>Setelah menyimpan, tambahkan 5 foto wajah siswa baru ke folder
      <code>photos/[ID_yang_dibuat]/</code> lalu jalankan ulang
      <code>python train_faces.py</code> agar sistem mengenali wajahnya.</p>
    </div>

    <button type="submit" class="w3-button w3-indigo w3-round">Simpan</button>
    <a href="/students" class="w3-button w3-grey w3-round">Batal</a>
  </form>
</div>

<?= view('layout/footer') ?>