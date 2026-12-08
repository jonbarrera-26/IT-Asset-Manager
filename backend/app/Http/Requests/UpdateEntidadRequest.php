<?php

namespace App\Http\Requests;

/**
 * Valida los datos para actualizar una entidad (PUT /entidades/{id}).
 *
 * PUT reemplaza el recurso completo, por eso exige los mismos campos que la creación.
 * Reutilizamos reglas y mensajes heredando de StoreEntidadRequest.
 * fecha_creacion no está en las reglas: si el cliente la envía, se ignora.
 */
class UpdateEntidadRequest extends StoreEntidadRequest
{
}
