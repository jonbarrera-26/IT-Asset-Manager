<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;

/**
 * Seeder principal: se ejecuta con "php artisan db:seed" o "migrate --seed".
 */
class DatabaseSeeder extends Seeder
{
    /**
     * Carga los datos de ejemplo del proyecto.
     */
    public function run(): void
    {
        $this->call(EntidadSeeder::class);
    }
}
