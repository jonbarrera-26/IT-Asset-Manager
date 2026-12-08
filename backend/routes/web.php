<?php

use Illuminate\Support\Facades\Route;

/*
| Ruta raíz: en lugar de la página de bienvenida de Laravel,
| devuelve un pequeño índice JSON con las rutas disponibles de la API.
*/
Route::get('/', function () {
    return response()->json([
        'proyecto' => 'IT Asset Manager',
        'rutas' => [
            'GET /entidades',
            'GET /entidades/{id}',
            'POST /entidades',
            'PUT /entidades/{id}',
            'DELETE /entidades/{id}',
        ],
        'nota' => 'Las mismas rutas existen también con el prefijo /api.',
    ]);
});
