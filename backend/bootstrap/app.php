<?php

use Illuminate\Database\Eloquent\ModelNotFoundException;
use Illuminate\Foundation\Application;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Foundation\Configuration\Middleware;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use Illuminate\Validation\ValidationException;
use Symfony\Component\HttpKernel\Exception\HttpExceptionInterface;
use Symfony\Component\HttpKernel\Exception\NotFoundHttpException;

/**
 * Indica si una petición pertenece a la API y debe recibir errores en JSON.
 */
$esPeticionApi = fn (Request $request): bool => $request->is('api/*', 'entidades', 'entidades/*')
    || $request->expectsJson();

return Application::configure(basePath: dirname(__DIR__))
    ->withRouting(
        web: __DIR__.'/../routes/web.php',
        // Registra routes/api.php con el prefijo /api (por ejemplo /api/entidades).
        api: __DIR__.'/../routes/api.php',
        commands: __DIR__.'/../routes/console.php',
        health: '/up',
        // Registra las mismas rutas sin prefijo, como pide la evaluación (/entidades).
        then: function () {
            Route::middleware('api')->group(base_path('routes/api.php'));
        },
    )
    ->withMiddleware(function (Middleware $middleware): void {
        //
    })
    ->withExceptions(function (Exceptions $exceptions) use ($esPeticionApi): void {
        // Para la API, todos los errores se devuelven como JSON con la clave "mensaje".
        $exceptions->shouldRenderJsonWhen($esPeticionApi);

        $exceptions->render(function (Throwable $e, Request $request) use ($esPeticionApi) {
            // Las peticiones que no son de la API conservan el comportamiento de Laravel.
            if (! $esPeticionApi($request)) {
                return null;
            }

            // 422: datos inválidos. Se devuelven los errores de cada campo.
            if ($e instanceof ValidationException) {
                return response()->json([
                    'mensaje' => 'Los datos enviados no son válidos.',
                    'errores' => $e->errors(),
                ], 422);
            }

            // 404: Laravel convierte ModelNotFoundException (findOrFail) en NotFoundHttpException.
            if ($e instanceof NotFoundHttpException) {
                $mensaje = $e->getPrevious() instanceof ModelNotFoundException
                    ? 'Entidad no encontrada.'
                    : 'Recurso no encontrado.';

                return response()->json(['mensaje' => $mensaje], 404);
            }

            // Otros errores HTTP conocidos (por ejemplo 405 método no permitido).
            if ($e instanceof HttpExceptionInterface) {
                return response()->json(
                    ['mensaje' => 'La petición no se pudo procesar.'],
                    $e->getStatusCode(),
                );
            }

            // 500: error inesperado. El detalle queda en el log, nunca en la respuesta,
            // para no exponer rutas, consultas SQL ni trazas.
            return response()->json(['mensaje' => 'Error interno del servidor.'], 500);
        });
    })->create();
