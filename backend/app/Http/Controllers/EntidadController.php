<?php

namespace App\Http\Controllers;

use App\Http\Requests\StoreEntidadRequest;
use App\Http\Requests\UpdateEntidadRequest;
use App\Http\Resources\EntidadResource;
use App\Models\Entidad;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;
use Illuminate\Http\Response;

/**
 * Controlador RESTful de entidades (activos tecnológicos).
 *
 * Cada método corresponde a un endpoint CRUD. Los errores (404, 422, 500)
 * no se gestionan aquí: los convierte a JSON el manejador de excepciones
 * configurado en bootstrap/app.php.
 */
class EntidadController extends Controller
{
    /**
     * GET /entidades: lista todas las entidades ordenadas por id. Responde 200.
     */
    public function index(): AnonymousResourceCollection
    {
        return EntidadResource::collection(Entidad::orderBy('id')->get());
    }

    /**
     * POST /entidades: crea una entidad. Responde 201.
     *
     * Antes de entrar aquí, StoreEntidadRequest ya validó los datos.
     */
    public function store(StoreEntidadRequest $request): JsonResponse
    {
        // Solo usamos los campos validados; fecha_creacion la asigna Eloquent.
        $entidad = Entidad::create($request->validated());

        // refresh() relee el registro para devolver la fecha exacta guardada en la base de datos.
        return (new EntidadResource($entidad->refresh()))
            ->response()
            ->setStatusCode(Response::HTTP_CREATED);
    }

    /**
     * GET /entidades/{id}: devuelve una entidad. Responde 200 o 404.
     */
    public function show(int $id): EntidadResource
    {
        // findOrFail lanza ModelNotFoundException si no existe; se convierte en 404.
        return new EntidadResource(Entidad::findOrFail($id));
    }

    /**
     * PUT /entidades/{id}: actualiza una entidad. Responde 200, 404 o 422.
     */
    public function update(UpdateEntidadRequest $request, int $id): EntidadResource
    {
        $entidad = Entidad::findOrFail($id);

        // update() solo toca nombre, descripcion y estado; fecha_creacion se conserva.
        $entidad->update($request->validated());

        return new EntidadResource($entidad);
    }

    /**
     * DELETE /entidades/{id}: elimina una entidad. Responde 204 sin cuerpo, o 404.
     */
    public function destroy(int $id): Response
    {
        Entidad::findOrFail($id)->delete();

        return response()->noContent();
    }
}
