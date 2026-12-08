# Imagen del Back-End Laravel.
# Proporciona PHP y Composer dentro del contenedor, sin instalarlos en el equipo.

# PHP 8.5 en modo CLI (Laravel 13 requiere PHP 8.3 o superior).
# La imagen oficial ya incluye las extensiones pdo_sqlite, mbstring y openssl.
FROM php:8.5-cli

# unzip lo usa Composer para descomprimir paquetes.
RUN apt-get update \
    && apt-get install -y --no-install-recommends unzip \
    && rm -rf /var/lib/apt/lists/*

# Copiamos el binario de Composer desde su imagen oficial.
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer

# El repositorio completo se monta en /proyecto (ver docker-compose.yml).
WORKDIR /proyecto/backend

EXPOSE 8000

# El script prepara dependencias, .env y base de datos, y arranca el servidor.
CMD ["sh", "docker-entrypoint.sh"]
