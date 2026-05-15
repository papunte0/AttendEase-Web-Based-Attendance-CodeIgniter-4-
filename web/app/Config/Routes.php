<?php

use CodeIgniter\Router\RouteCollection;

/**
 * @var RouteCollection $routes
 */
$routes->get('/', 'Dashboard::index');

// Siswa
$routes->get('students', 'Students::index');
$routes->get('students/create', 'Students::create');
$routes->post('students/store', 'Students::store');
$routes->get('students/edit/(:num)', 'Students::edit/$1');
$routes->post('students/update/(:num)', 'Students::update/$1');
$routes->get('students/delete/(:num)', 'Students::delete/$1');

// Absensi
$routes->get('attendance', 'Attendance::index');
$routes->get('attendance/create', 'Attendance::create');
$routes->post('attendance/store', 'Attendance::store');
$routes->get('attendance/edit/(:num)', 'Attendance::edit/$1');
$routes->post('attendance/update/(:num)', 'Attendance::update/$1');
$routes->get('attendance/delete/(:num)', 'Attendance::delete/$1');

// Izin
$routes->get('permissions', 'Permissions::index');
$routes->get('permissions/create', 'Permissions::create');
$routes->post('permissions/store', 'Permissions::store');
$routes->get('permissions/approve/(:num)', 'Permissions::approve/$1');
$routes->get('permissions/reject/(:num)', 'Permissions::reject/$1');
$routes->get('permissions/delete/(:num)', 'Permissions::delete/$1');

// API untuk Python
$routes->post('api/attendance', 'Api::attendance');