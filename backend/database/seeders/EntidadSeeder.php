<?php

namespace Database\Seeders;

use App\Models\Entidad;
use Illuminate\Database\Seeder;

/**
 * Carga 15 activos tecnológicos ficticios.
 *
 * Los datos son los mismos que frontend/public/data/activos.json y
 * python/ejemplos/activos_validos.csv (una prueba automatizada lo comprueba).
 * Incluyen activos e inactivos, descripciones de distinta longitud
 * y descripciones faltantes (nulas, vacías o solo con espacios).
 */
class EntidadSeeder extends Seeder
{
    /**
     * Devuelve los datos de ejemplo. Las fechas están en UTC.
     *
     * @return array<int, array<string, mixed>>
     */
    public static function datos(): array
    {
        return [
            ['id' => 1, 'nombre' => 'Laptop de desarrollo LAP-001', 'descripcion' => 'Laptop de 14 pulgadas con 16 GB de RAM y SSD de 512 GB asignada al equipo de desarrollo web.', 'estado' => 'activo', 'fecha_creacion' => '2026-01-15 09:00:00'],
            ['id' => 2, 'nombre' => 'Monitor de oficina MON-014', 'descripcion' => 'Monitor de 24 pulgadas Full HD.', 'estado' => 'activo', 'fecha_creacion' => '2026-01-20 10:30:00'],
            ['id' => 3, 'nombre' => 'Impresora láser IMP-003', 'descripcion' => '', 'estado' => 'inactivo', 'fecha_creacion' => '2026-02-02 08:15:00'],
            ['id' => 4, 'nombre' => 'Servidor de aplicaciones SRV-001', 'descripcion' => 'Servidor en rack de 1U con dos procesadores de 16 núcleos, 128 GB de RAM y almacenamiento RAID 10; aloja las aplicaciones internas de prueba y su base de datos de ensayo.', 'estado' => 'activo', 'fecha_creacion' => '2026-02-10 14:00:00'],
            ['id' => 5, 'nombre' => 'Switch de red SWT-002', 'descripcion' => 'Switch administrable de 24 puertos Gigabit con 4 enlaces SFP para la planta baja.', 'estado' => 'activo', 'fecha_creacion' => '2026-02-18 11:45:00'],
            ['id' => 6, 'nombre' => 'Almacenamiento en red NAS-001', 'descripcion' => null, 'estado' => 'activo', 'fecha_creacion' => '2026-03-01 09:20:00'],
            ['id' => 7, 'nombre' => 'Computadora de escritorio PC-021', 'descripcion' => 'Equipo compacto de escritorio para el área de soporte con Windows 11.', 'estado' => 'activo', 'fecha_creacion' => '2026-03-05 16:10:00'],
            ['id' => 8, 'nombre' => 'Laptop de ventas LAP-017', 'descripcion' => 'Laptop retirada por batería defectuosa; pendiente de diagnóstico.', 'estado' => 'inactivo', 'fecha_creacion' => '2026-03-12 13:00:00'],
            ['id' => 9, 'nombre' => 'Router perimetral RTR-001', 'descripcion' => '   ', 'estado' => 'inactivo', 'fecha_creacion' => '2026-03-20 07:50:00'],
            ['id' => 10, 'nombre' => 'Monitor de diseño MON-022', 'descripcion' => 'Monitor 4K calibrado.', 'estado' => 'inactivo', 'fecha_creacion' => '2026-04-01 12:00:00'],
            ['id' => 11, 'nombre' => 'Disco externo DSK-005', 'descripcion' => 'Disco USB de 2 TB para respaldos semanales.', 'estado' => 'activo', 'fecha_creacion' => '2026-04-08 15:30:00'],
            ['id' => 12, 'nombre' => 'Punto de acceso inalámbrico WAP-004', 'descripcion' => 'Punto de acceso Wi-Fi 6 instalado en la sala de reuniones del segundo piso.', 'estado' => 'activo', 'fecha_creacion' => '2026-04-15 10:05:00'],
            ['id' => 13, 'nombre' => 'Impresora multifunción IMP-009', 'descripcion' => null, 'estado' => 'activo', 'fecha_creacion' => '2026-04-22 09:40:00'],
            ['id' => 14, 'nombre' => 'Servidor de respaldo SRV-004', 'descripcion' => 'Servidor torre dado de baja tras la migración de respaldos al nuevo almacenamiento; se conserva para consulta de registros históricos.', 'estado' => 'inactivo', 'fecha_creacion' => '2026-05-03 17:25:00'],
            ['id' => 15, 'nombre' => 'Computadora de escritorio PC-008', 'descripcion' => 'Equipo de recepción reemplazado por un modelo compacto.', 'estado' => 'inactivo', 'fecha_creacion' => '2026-05-10 08:00:00'],
        ];
    }

    /**
     * Inserta los datos. findOrNew + save permite ejecutar el seeder varias veces sin duplicar
     * registros: restaura los activos 1 a 15 a sus valores originales y no toca los demás.
     * En Docker solo se ejecuta automáticamente con una base nueva (ver docker-entrypoint.sh).
     */
    public function run(): void
    {
        foreach (self::datos() as $fila) {
            $entidad = Entidad::findOrNew($fila['id']);
            // forceFill permite fijar id y fecha_creacion, que no son asignables desde la API.
            $entidad->forceFill($fila)->save();
        }
    }
}
