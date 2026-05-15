<?= view('layout/header') ?>

<div class="w3-row w3-margin-bottom">
  <div class="w3-half"><h4 class="w3-text-indigo"><i class="fas fa-file-alt"></i> Pengajuan Izin</h4></div>
  <div class="w3-half w3-right-align">
    <a href="/permissions/create" class="w3-button w3-indigo w3-round">+ Ajukan Izin</a>
  </div>
</div>

<div class="w3-card w3-white w3-round-large w3-padding">
  <table class="w3-table w3-striped w3-bordered w3-hoverable">
    <thead><tr class="w3-indigo">
      <th>#</th><th>Nama</th><th>Tanggal</th><th>Alasan</th><th>Status</th><th>Aksi</th>
    </tr></thead>
    <tbody>
      <?php if (empty($permissions)): ?>
        <tr><td colspan="6" class="w3-center w3-text-grey">Belum ada pengajuan</td></tr>
      <?php else: ?>
        <?php foreach ($permissions as $i => $p): ?>
        <tr>
          <td><?= $i + 1 ?></td>
          <td><?= $p['name'] ?></td>
          <td><?= $p['date'] ?></td>
          <td><?= $p['reason'] ?></td>
          <td>
            <?php if ($p['approval_status'] == 'PENDING'): ?>
              <span class="w3-tag w3-grey w3-round">PENDING</span>
            <?php elseif ($p['approval_status'] == 'APPROVED'): ?>
              <span class="w3-tag w3-green w3-round">APPROVED</span>
            <?php else: ?>
              <span class="w3-tag w3-red w3-round">REJECTED</span>
            <?php endif; ?>
          </td>
          <td>
            <?php if ($p['approval_status'] == 'PENDING'): ?>
              <a href="/permissions/approve/<?= $p['id'] ?>"
                 class="w3-button w3-small w3-green w3-round"
                 onclick="return confirm('Approve izin ini?')">Approve</a>
              <a href="/permissions/reject/<?= $p['id'] ?>"
                 class="w3-button w3-small w3-orange w3-round"
                 onclick="return confirm('Reject?')">Reject</a>
            <?php endif; ?>
            <a href="/permissions/delete/<?= $p['id'] ?>"
               class="w3-button w3-small w3-red w3-round"
               onclick="return confirm('Hapus?')">Hapus</a>
          </td>
        </tr>
        <?php endforeach; ?>
      <?php endif; ?>
    </tbody>
  </table>
</div>

<?= view('layout/footer') ?>