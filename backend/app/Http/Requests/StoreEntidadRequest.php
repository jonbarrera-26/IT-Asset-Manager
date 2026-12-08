<?php

namespace App\Http\Requests;

use App\Models\Entidad;
use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

/**
 * Valida los datos para crear una entidad (POST /entidades).
 *
 * Si la validación falla, Laravel lanza una ValidationException
 * que se transforma en una respuesta JSON con código 422.
 */
class StoreEntidadRequest extends FormRequest
{
    /**
     * La evaluación no pide autenticación: cualquier cliente puede usar la API.
     */
    public function authorize(): bool
    {
        return true;
    }

    /**
     * Reglas de validación.
     *
     * - nombre: obligatorio, texto de hasta 255 caracteres.
     * - descripcion: opcional; puede ser nula o vacía (supuesto documentado en el README).
     * - estado: obligatorio, solo "activo" o "inactivo".
     */
    public function rules(): array
    {
        return [
            'nombre' => ['required', 'string', 'max:255'],
            'descripcion' => ['nullable', 'string', 'max:5000'],
            'estado' => ['required', 'string', Rule::in(Entidad::ESTADOS)],
        ];
    }

    /**
     * Mensajes de error en español.
     */
    public function messages(): array
    {
        return [
            'nombre.required' => 'El nombre es obligatorio.',
            'nombre.string' => 'El nombre debe ser un texto.',
            'nombre.max' => 'El nombre no puede superar los 255 caracteres.',
            'descripcion.string' => 'La descripción debe ser un texto.',
            'descripcion.max' => 'La descripción no puede superar los 5000 caracteres.',
            'estado.required' => 'El estado es obligatorio.',
            'estado.string' => 'El estado debe ser un texto.',
            'estado.in' => 'El estado debe ser "activo" o "inactivo".',
        ];
    }
}
