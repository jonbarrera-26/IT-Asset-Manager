<?php

use App\Http\Controllers\EntidadController;
use Illuminate\Support\Facades\Route;

/*
| Rutas de la API de entidades.
|
| bootstrap/app.php carga este archivo dos veces:
|   - con el prefijo /api  (convención de Laravel): /api/entidades
|   - sin prefijo          (rutas pedidas en la evaluación): /entidades
|
| Ambas usan el grupo de middleware "api" (sin sesiones ni protección CSRF).
*/

Route::controller(EntidadController::class)->group(function () {
    Route::get('/entidades', 'index');
    Route::post('/entidades', 'store');
    // whereNumber hace que un id no numérico (por ejemplo /entidades/abc) responda 404.
    Route::get('/entidades/{id}', 'show')->whereNumber('id');
    Route::put('/entidades/{id}', 'update')->whereNumber('id');
    Route::delete('/entidades/{id}', 'destroy')->whereNumber('id');
});
