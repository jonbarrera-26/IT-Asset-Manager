<?php

namespace App\Http\Resources;

use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

/**
 * Define el formato JSON con el que la API devuelve una entidad.
 *
 * Centralizar el formato aquí garantiza respuestas consistentes
 * en todos los endpoints. Laravel envuelve el resultado en la clave "data".
 */
class EntidadResource extends JsonResource
{
    /**
     * Convierte el modelo en un arreglo para el JSON.
     */
    public function toArray(Request $request): array
    {
        return [
            'id' => $this->id,
            'nombre' => $this->nombre,
            'descripcion' => $this->descripcion,
            'estado' => $this->estado,
            // Formato ISO 8601 en UTC, por ejemplo 2026-01-15T09:00:00Z.
            'fecha_creacion' => $this->fecha_creacion?->utc()->format('Y-m-d\TH:i:s\Z'),
        ];
    }
}
