#!/bin/sh
# Prepara y arranca la API Laravel dentro del contenedor.
# Cada paso se puede repetir sin romper nada ni sobrescribir los datos existentes.
set -e

# 1. Dependencias PHP según composer.lock (versiones exactas).
composer install --no-interaction --prefer-dist

# 2. Archivo de entorno: se crea a partir del ejemplo si no existe.
if [ ! -f .env ]; then
    cp .env.example .env
fi

# 3. Clave de la aplicación: solo se genera si está vacía.
if ! grep -q '^APP_KEY=base64:' .env; then
    php artisan key:generate --no-interaction
fi

# 4. Base de datos SQLite: se crea el archivo si no existe.
#    Por defecto database/database.sqlite; DB_DATABASE permite usar otra
#    (por ejemplo, una base descartable para pruebas manuales).
ARCHIVO_BD="${DB_DATABASE:-database/database.sqlite}"
touch "$ARCHIVO_BD"

# 5. ¿Es una base nueva? Se considera nueva si todavía no tiene la tabla "entidades".
#    Se comprueba ANTES de migrar, porque después la tabla siempre existe.
TABLA_EXISTE=$(php -r '
    try {
        $bd = new PDO("sqlite:" . $argv[1]);
        echo $bd->query("SELECT COUNT(*) FROM sqlite_master WHERE type = '"'"'table'"'"' AND name = '"'"'entidades'"'"'")->fetchColumn();
    } catch (Throwable $e) {
        echo 0;
    }
' "$ARCHIVO_BD")

# 6. Migraciones: crean o actualizan las tablas sin borrar datos.
php artisan migrate --force --no-interaction

# 7. Datos de ejemplo: SOLO en una base nueva. En los arranques posteriores se
#    conservan las altas, ediciones y eliminaciones hechas con la API.
#    Para volver a cargarlos a mano: php artisan db:seed
if [ "$TABLA_EXISTE" = "0" ]; then
    echo "Base de datos nueva: se cargan los 15 activos de ejemplo."
    php artisan db:seed --force --no-interaction
else
    echo "Base de datos existente: se conservan sus datos (no se ejecuta el seeder)."
fi

# 8. Servidor de desarrollo accesible desde fuera del contenedor.
#    Se usa el servidor integrado de PHP con el enrutador de Laravel (lo mismo
#    que hace "artisan serve"), porque "artisan serve" no transmite variables
#    como DB_DATABASE a sus procesos y la API usaría otra base de datos.
#    El enrutador espera ejecutarse desde la carpeta public/.
#    display_errors=stderr envía los avisos de PHP al log del contenedor, nunca a la respuesta.
cd public
exec php -d display_errors=stderr -S 0.0.0.0:8000 ../vendor/laravel/framework/src/Illuminate/Foundation/resources/server.php
