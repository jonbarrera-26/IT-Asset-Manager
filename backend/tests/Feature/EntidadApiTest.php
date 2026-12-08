<?php

namespace Tests\Feature;

use App\Models\Entidad;
use Database\Seeders\EntidadSeeder;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Route;
use RuntimeException;
use Tests\TestCase;

/**
 * Pruebas automatizadas de los endpoints de la API de entidades.
 *
 * Usan una base de datos SQLite en memoria (ver phpunit.xml) que se
 * reinicia en cada prueba gracias al trait RefreshDatabase.
 */
class EntidadApiTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Antes de cada prueba se cargan los 15 activos de ejemplo.
     */
    protected function setUp(): void
    {
        parent::setUp();
        $this->seed(EntidadSeeder::class);
    }

    /**
     * Datos válidos reutilizados en varias pruebas.
     */
    private function datosValidos(): array
    {
        return [
            'nombre' => 'Laptop de prueba LAP-999',
            'descripcion' => 'Equipo creado desde la prueba automatizada.',
            'estado' => 'activo',
        ];
    }

    public function test_lista_todas_las_entidades(): void
    {
        $this->getJson('/entidades')
            ->assertOk()
            ->assertJsonCount(15, 'data')
            ->assertJsonPath('data.0.id', 1)
            ->assertJsonStructure(['data' => [['id', 'nombre', 'descripcion', 'estado', 'fecha_creacion']]]);
    }

    public function test_las_rutas_con_prefijo_api_devuelven_lo_mismo(): void
    {
        $sinPrefijo = $this->getJson('/entidades')->assertOk()->json();
        $conPrefijo = $this->getJson('/api/entidades')->assertOk()->json();

        $this->assertSame($sinPrefijo, $conPrefijo);
    }

    public function test_consulta_una_entidad_por_id(): void
    {
        $this->getJson('/entidades/4')
            ->assertOk()
            ->assertJsonPath('data.id', 4)
            ->assertJsonPath('data.nombre', 'Servidor de aplicaciones SRV-001')
            ->assertJsonPath('data.estado', 'activo')
            ->assertJsonPath('data.fecha_creacion', '2026-02-10T14:00:00Z');
    }

    public function test_consultar_un_id_inexistente_devuelve_404(): void
    {
        $this->getJson('/entidades/9999')
            ->assertNotFound()
            ->assertExactJson(['mensaje' => 'Entidad no encontrada.']);
    }

    public function test_un_id_no_numerico_devuelve_404(): void
    {
        $this->getJson('/entidades/abc')
            ->assertNotFound()
            ->assertJsonPath('mensaje', 'Recurso no encontrado.');
    }

    public function test_crea_una_entidad_valida(): void
    {
        $respuesta = $this->postJson('/entidades', $this->datosValidos())
            ->assertCreated()
            ->assertJsonPath('data.nombre', 'Laptop de prueba LAP-999')
            ->assertJsonPath('data.estado', 'activo');

        // La fecha de creación se genera automáticamente.
        $this->assertNotNull($respuesta->json('data.fecha_creacion'));
        $this->assertDatabaseHas('entidades', ['nombre' => 'Laptop de prueba LAP-999']);
        $this->assertDatabaseCount('entidades', 16);
    }

    public function test_crea_una_entidad_sin_descripcion(): void
    {
        // Descripción nula y descripción vacía son válidas (supuesto documentado).
        $this->postJson('/entidades', ['nombre' => 'Monitor MON-998', 'descripcion' => null, 'estado' => 'inactivo'])
            ->assertCreated()
            ->assertJsonPath('data.descripcion', null);

        $this->postJson('/entidades', ['nombre' => 'Monitor MON-997', 'descripcion' => '', 'estado' => 'inactivo'])
            ->assertCreated();
    }

    public function test_crear_con_datos_invalidos_devuelve_422(): void
    {
        $this->postJson('/entidades', ['nombre' => '', 'descripcion' => 123, 'estado' => 'roto'])
            ->assertUnprocessable()
            ->assertJsonPath('mensaje', 'Los datos enviados no son válidos.')
            ->assertJsonValidationErrors(['nombre', 'descripcion', 'estado'], 'errores');

        // No se creó ningún registro.
        $this->assertDatabaseCount('entidades', 15);
    }

    public function test_crear_sin_campos_obligatorios_devuelve_422(): void
    {
        $this->postJson('/entidades', [])
            ->assertUnprocessable()
            ->assertJsonValidationErrors(['nombre', 'estado'], 'errores');
    }

    public function test_el_cliente_no_puede_fijar_la_fecha_de_creacion(): void
    {
        $datos = $this->datosValidos() + ['fecha_creacion' => '2000-01-01T00:00:00Z'];

        $respuesta = $this->postJson('/entidades', $datos)->assertCreated();

        $this->assertNotSame('2000-01-01T00:00:00Z', $respuesta->json('data.fecha_creacion'));
    }

    public function test_actualiza_una_entidad_valida(): void
    {
        $this->putJson('/entidades/2', [
            'nombre' => 'Monitor de oficina MON-014',
            'descripcion' => 'Monitor reasignado a recepción.',
            'estado' => 'inactivo',
        ])
            ->assertOk()
            ->assertJsonPath('data.id', 2)
            ->assertJsonPath('data.descripcion', 'Monitor reasignado a recepción.')
            ->assertJsonPath('data.estado', 'inactivo');

        $this->assertDatabaseHas('entidades', ['id' => 2, 'estado' => 'inactivo']);
    }

    public function test_actualizar_con_datos_invalidos_devuelve_422(): void
    {
        $this->putJson('/entidades/2', ['nombre' => str_repeat('x', 256), 'estado' => 'ACTIVO'])
            ->assertUnprocessable()
            ->assertJsonValidationErrors(['nombre', 'estado'], 'errores');

        // El registro no cambió.
        $this->assertDatabaseHas('entidades', ['id' => 2, 'nombre' => 'Monitor de oficina MON-014', 'estado' => 'activo']);
    }

    public function test_actualizar_un_id_inexistente_devuelve_404(): void
    {
        $this->putJson('/entidades/9999', $this->datosValidos())
            ->assertNotFound()
            ->assertJsonPath('mensaje', 'Entidad no encontrada.');
    }

    public function test_la_fecha_de_creacion_se_conserva_al_actualizar(): void
    {
        $original = $this->getJson('/entidades/1')->json('data.fecha_creacion');

        // Avanzamos el reloj un día para que una sobrescritura accidental fuera visible.
        $this->travel(1)->days();

        $this->putJson('/entidades/1', $this->datosValidos() + ['fecha_creacion' => '2030-01-01T00:00:00Z'])
            ->assertOk()
            ->assertJsonPath('data.fecha_creacion', $original);

        $this->assertSame($original, $this->getJson('/entidades/1')->json('data.fecha_creacion'));
    }

    public function test_elimina_una_entidad(): void
    {
        $this->deleteJson('/entidades/3')->assertNoContent();

        $this->assertDatabaseMissing('entidades', ['id' => 3]);
        $this->getJson('/entidades/3')->assertNotFound();
    }

    public function test_eliminar_un_id_inexistente_devuelve_404(): void
    {
        $this->deleteJson('/entidades/9999')->assertNotFound();
        $this->assertDatabaseCount('entidades', 15);
    }

    public function test_un_error_inesperado_devuelve_500_sin_detalles_internos(): void
    {
        // Ruta temporal, solo para esta prueba, que lanza una excepción con información "sensible".
        Route::middleware('api')->get('/entidades/prueba-error', function () {
            throw new RuntimeException('SQLSTATE: detalle interno /var/www/secreto');
        });

        $respuesta = $this->getJson('/entidades/prueba-error')
            ->assertStatus(500)
            ->assertExactJson(['mensaje' => 'Error interno del servidor.']);

        $this->assertStringNotContainsString('secreto', $respuesta->getContent());
    }

    public function test_los_datos_del_seeder_coinciden_con_el_json_del_frontend(): void
    {
        $rutaJson = base_path('../frontend/public/data/activos.json');

        if (! file_exists($rutaJson)) {
            $this->markTestSkipped('No se encontró el JSON del Front-End (se ejecuta fuera del repositorio).');
        }

        $esperado = json_decode(file_get_contents($rutaJson), true);

        $this->assertSame($esperado, $this->getJson('/entidades')->json('data'));
    }
}
