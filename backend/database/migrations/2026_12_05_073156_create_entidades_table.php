<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

/**
 * Migración que crea la tabla "entidades" (activos tecnológicos).
 *
 * Contiene exactamente los atributos pedidos en la evaluación:
 * id, nombre, descripcion, estado y fecha_creacion.
 */
return new class extends Migration
{
    /**
     * Crea la tabla.
     */
    public function up(): void
    {
        Schema::create('entidades', function (Blueprint $table) {
            // Entero autoincremental y clave primaria.
            $table->id();

            // Nombre del activo, obligatorio.
            $table->string('nombre');

            // Descripción larga; admite nulo para poder detectar descripciones faltantes.
            $table->text('descripcion')->nullable();

            // Solo se permiten dos estados.
            $table->enum('estado', ['activo', 'inactivo']);

            // Fecha de creación: se rellena automáticamente y no cambia al actualizar.
            $table->timestamp('fecha_creacion')->useCurrent();
        });
    }

    /**
     * Elimina la tabla (permite revertir la migración).
     */
    public function down(): void
    {
        Schema::dropIfExists('entidades');
    }
};
