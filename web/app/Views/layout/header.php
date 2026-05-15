<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AttendEase</title>
<link rel="stylesheet" href="https://www.w3schools.com/w3css/4/w3.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<style>
  body { font-family: Arial, sans-serif; }
  .sidebar { height: 100%; width: 220px; position: fixed; top: 0; left: 0; background-color: #1a237e; overflow-x: hidden; }
  .sidebar a { color: #e8eaf6; display: block; padding: 14px 20px; text-decoration: none; font-size: 15px; }
  .sidebar a:hover { background-color: #283593; }
  .sidebar a.active { background-color: #3949ab; }
  .sidebar .brand { background-color: #0d1464; padding: 20px; color: white; }
  .main { margin-left: 220px; padding: 24px; }
  .top-bar { background-color: #1a237e; color: white; padding: 14px 24px; margin-left: 220px; }
</style>
</head>
<body class="w3-light-grey">

<!-- Sidebar -->
<div class="sidebar">
  <div class="brand">
    <h4 class="w3-margin-0"><i class="fas fa-graduation-cap"></i> AttendEase</h4>
    <small style="color:#9fa8da;">Class Attendance</small>
  </div>
  <a href="/"><i class="fas fa-home w3-margin-right"></i> Dashboard</a>
  <a href="/students"><i class="fas fa-users w3-margin-right"></i> Data Siswa</a>
  <a href="/attendance"><i class="fas fa-clipboard-list w3-margin-right"></i> Absensi</a>
  <a href="/permissions"><i class="fas fa-file-alt w3-margin-right"></i> Pengajuan Izin</a>
</div>

<!-- Main Content -->
<div class="main">