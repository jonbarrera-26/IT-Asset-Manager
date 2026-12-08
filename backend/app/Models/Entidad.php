<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

/**
 * Modelo Eloquent que representa un activo tecnológico.
 *
 * @property int $id
 * @property string $nombre
 * @property string|null $descripcion
 * @property string $estado
 * @property \Illuminate\Support\Carbon $fecha_creacion
 */
class Entidad extends Model
{
    /**
     * Estados permitidos. Se reutilizan en las validaciones.
     */
    public const ESTADOS = ['activo', 'inactivo'];

    /**
     * Laravel pluralizaría "Entidad" como "entidads"; indicamos el nombre real de la tabla.
     */
    protected $table = 'entidades';

    /**
     * La columna de fecha de creación se llama "fecha_creacion".
     * Eloquent la rellena al crear el registro.
     */
    public const CREATED_AT = 'fecha_creacion';

    /**
     * No existe columna de actualización: así fecha_creacion se conserva
     * y la tabla tiene solo los atributos pedidos.
     */
    public const UPDATED_AT = null;

    /**
     * Campos que se pueden asignar en bloque desde una petición.
     * fecha_creacion e id quedan fuera para que el cliente no pueda modificarlos.
     */
    protected $fillable = ['nombre', 'descripcion', 'estado'];

    /**
     * Conversión de tipos al leer y escribir atributos.
     */
    protected function casts(): array
    {
        return [
            'fecha_creacion' => 'datetime',
        ];
    }
}
