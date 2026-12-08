# IT Asset Manager

Proyecto de evaluación técnica para **Desarrollador Web Junior**: gestión de activos tecnológicos (laptops, monitores, impresoras, servidores, equipos de red y almacenamiento) en cinco secciones independientes.

| Sección | Qué contiene | Carpeta |
|---------|--------------|---------|
| 1. Back-End PHP | API RESTful con Laravel y SQLite | `backend/` |
| 2. Back-End Python | Script que genera un informe JSON a partir de un CSV | `python/reportes/` |
| 3. Front-End React | Lista de activos con filtros, a partir de un JSON estático | `frontend/` |
| 4. Panel con CSS | Dashboard responsive integrado en la aplicación React | `frontend/src/estilos/` |
| 5. Algoritmo | Las tres entidades con las descripciones más largas | `python/algoritmos/` |

Todos los datos son **ficticios**.

## Objetivo

Demostrar un proyecto funcional, fácil de instalar y de evaluar, con código sencillo y comentado en español que un desarrollador junior pueda explicar y mantener. Se evitan deliberadamente la autenticación, los roles y los servicios externos, porque no se piden.

## Tecnologías y versiones utilizadas

| Herramienta | Versión verificada | Dónde se usa |
|-------------|--------------------|--------------|
| PHP | 8.5.13 (imagen `php:8.5-cli`) | API |
| Laravel | 13.45.0 | API |
| Composer | 2.11.3 | Dependencias PHP |
| SQLite | 3.46.1 (extensión PDO de PHP) | Base de datos |
| PHPUnit | 12 (incluido en Laravel) | Pruebas de la API |
| Python | 3.9.6 (macOS) y 3.12.16 (Docker) | Informe CSV y algoritmo (solo biblioteca estándar) |
| Node.js / npm | 24.19.0 / 11.17.0 (macOS) y 24.23.0 / 11.21.3 (Docker) | Front-End |
| React | 19.3.1 | Front-End |
| Vite | 8.4.1 | Servidor de desarrollo y compilación |
| Vitest / Testing Library / jsdom | 5.1.2 / 16.3.3 / 31.0.1 | Pruebas de React |
| Docker / Docker Compose | 29.7.2 / v5.4.0 | Ejecución de todo el proyecto |

Las dependencias están fijadas con `backend/composer.lock` y `frontend/package-lock.json`.

## Arquitectura

```
                ┌───────────────────────────┐
  Navegador ──► │ React + Vite (5173)       │──fetch──► public/data/activos.json   (modo predeterminado)
                │ secciones 3 y 4           │──fetch──► API Laravel /entidades      (modo opcional VITE_API_URL)
                └───────────────────────────┘
                ┌───────────────────────────┐
  curl/cliente ►│ Laravel (8000)            │──Eloquent──► SQLite
                │ rutas → controlador → modelo
                │ Form Requests (validación) │
                │ Resource (formato JSON)    │
                └───────────────────────────┘
  Terminal ───► python/reportes/generar_informe.py   CSV ──► informe JSON
  Terminal ───► python/algoritmos/top_descripciones.py
```

- **API (MVC):** `routes/api.php` → `EntidadController` → modelo `Entidad`. La validación está en `StoreEntidadRequest` y `UpdateEntidadRequest`, el formato de salida en `EntidadResource` y los errores JSON en `bootstrap/app.php`.
- **React:** `InventarioActivos` concentra el estado (`useState`) y la carga de datos (`useEffect`); el resto son componentes de presentación reutilizables.
- **Datos coherentes:** `frontend/public/data/activos.json`, `python/ejemplos/activos_validos.csv` y el seeder de Laravel contienen los mismos 15 activos. Hay pruebas automáticas que lo comprueban.

## Estructura de carpetas

```
IT-Asset-Manager/
├── backend/                     # Sección 1: Laravel
│   ├── app/Http/Controllers/EntidadController.php
│   ├── app/Http/Requests/       # StoreEntidadRequest, UpdateEntidadRequest
│   ├── app/Http/Resources/EntidadResource.php
│   ├── app/Models/Entidad.php
│   ├── bootstrap/app.php        # rutas con y sin /api, errores JSON
│   ├── database/migrations/2026_12_05_073156_create_entidades_table.php
│   ├── database/seeders/EntidadSeeder.php
│   ├── routes/api.php
│   ├── tests/Feature/EntidadApiTest.php
│   ├── Dockerfile
│   └── docker-entrypoint.sh
├── frontend/                    # Secciones 3 y 4: React + Vite
│   ├── public/data/activos.json # JSON estático que simula la API
│   └── src/
│       ├── componentes/         # InventarioActivos, ListaActivos, FiltroEstado, ...
│       ├── servicios/obtenerActivos.js
│       ├── utilidades/activos.js
│       ├── estilos/             # base.css (componentes) y dashboard.css (panel)
│       └── pruebas/
├── python/
│   ├── reportes/generar_informe.py      # Sección 2
│   ├── algoritmos/top_descripciones.py  # Sección 5
│   ├── tests/                           # unittest de ambas secciones
│   └── ejemplos/                        # CSV válidos e inválidos, informe de ejemplo
├── docs/                        # evaluación, pruebas, progreso, defensa, uso de IA, capturas
├── docker-compose.yml
├── .env.example
└── README.md
```

## Instalación y ejecución con Docker (recomendada)

**Requisitos previos:** Docker Desktop (o Docker Engine con Compose v2) en ejecución. No hace falta instalar PHP, Composer, Node ni Python.

```bash
git clone <url-del-repositorio> IT-Asset-Manager
cd IT-Asset-Manager
docker compose up --build
```

En el primer arranque, el contenedor `backend` hace lo siguiente, sin pasos manuales:

1. instala las dependencias PHP desde `composer.lock`;
2. crea `backend/.env` a partir de `backend/.env.example` y genera `APP_KEY`;
3. crea el archivo SQLite `backend/database/database.sqlite`;
4. ejecuta las migraciones y, **solo si la base es nueva** (todavía no tiene la tabla `entidades`), carga los 15 activos de ejemplo;
5. inicia la API.

El contenedor `frontend` ejecuta `npm ci` e inicia Vite.

| Servicio | URL |
|----------|-----|
| Dashboard React | http://localhost:5173 |
| API Laravel | http://localhost:8000/entidades |
| Índice de rutas | http://localhost:8000/ |

Los puertos se publican **solo en 127.0.0.1**: no son accesibles desde otros equipos de la red. Se cambian con `BACKEND_PORT` y `FRONTEND_PORT` (ver `.env.example`).

Para detener: `Ctrl+C` y después `docker compose down`.

### Datos de ejemplo y persistencia

- Una base nueva recibe los 15 activos de ejemplo en el primer arranque.
- En los arranques posteriores, incluido `docker compose restart` o recrear el contenedor, **se conservan** las altas, ediciones y eliminaciones hechas con la API. El log del contenedor indica qué ocurrió: «Base de datos nueva: se cargan los 15 activos de ejemplo.» o «Base de datos existente: se conservan sus datos».
- Para volver a cargar los datos de ejemplo a mano: `docker compose exec backend php artisan db:seed`. Restaura los activos 1 a 15 a sus valores originales, recrea los eliminados y no toca los activos creados después.

### Base de datos descartable para pruebas manuales

```bash
DB_DATABASE=/tmp/prueba.sqlite docker compose up --build
```

La base se crea dentro del contenedor y desaparece al eliminarlo. `backend/database/database.sqlite` no se modifica.

### Scripts Python con Docker

```bash
docker compose run --rm python                                       # todas las pruebas Python
docker compose run --rm python python reportes/generar_informe.py ejemplos/activos_validos.csv --salida salida/informe.json
docker compose run --rm python python -m algoritmos.top_descripciones
```

## Instalación manual (sin Docker)

### Requisitos previos

| Herramienta | Versión mínima | Windows | macOS | Linux (Debian/Ubuntu) |
|-------------|----------------|---------|-------|------------------------|
| PHP con `pdo_sqlite` | 8.3 | instalador de php.net o Laragon | `brew install php` | `sudo apt install php-cli php-sqlite3 php-mbstring php-xml php-curl unzip` |
| Composer | 2.x | instalador de getcomposer.org | `brew install composer` | getcomposer.org |
| Node.js | 20.19 o 22.12+ (probado con 24) | instalador de nodejs.org | `brew install node` | nodejs.org o `nvm` |
| Python | 3.9 o superior | python.org | incluido o `brew install python` | `sudo apt install python3` |

### API Laravel

```bash
cd backend
composer install
cp .env.example .env              # Windows (PowerShell): Copy-Item .env.example .env
php artisan key:generate
touch database/database.sqlite    # Windows (PowerShell): New-Item database/database.sqlite
php artisan migrate --seed
php artisan serve                 # http://127.0.0.1:8000
```

### Front-End React

```bash
cd frontend
npm ci
npm run dev                       # http://localhost:5173
npm run build                     # compilación de producción en frontend/dist
```

**Modo opcional con la API real:** con la API en marcha, crea `frontend/.env.local` con `VITE_API_URL=http://localhost:8000` y reinicia `npm run dev`. Con Docker: `VITE_API_URL=http://localhost:8000 docker compose up`. Sin esa variable se usa siempre el JSON estático.

### Script Python (sección 2)

```bash
cd python
python3 reportes/generar_informe.py ejemplos/activos_validos.csv --salida salida/informe.json
python3 reportes/generar_informe.py --help
```

En Windows usa `py` en lugar de `python3`.

### Algoritmo (sección 5)

```bash
cd python
python3 -m algoritmos.top_descripciones
```

## Endpoints de la API

Las rutas existen **sin prefijo** (como pide la evaluación) y también con el prefijo `/api`, por convención de Laravel.

| Método | Ruta | Descripción | Respuestas |
|--------|------|-------------|------------|
| GET | `/entidades` | Lista todas las entidades | 200 |
| GET | `/entidades/{id}` | Consulta una entidad | 200, 404 |
| POST | `/entidades` | Crea una entidad | 201, 422 |
| PUT | `/entidades/{id}` | Actualiza una entidad (todos los campos) | 200, 404, 422 |
| DELETE | `/entidades/{id}` | Elimina una entidad | 204, 404 |

Campos: `id` (entero, automático), `nombre` (obligatorio, máx. 255), `descripcion` (opcional, puede ser nula o vacía), `estado` (`activo` o `inactivo`) y `fecha_creacion` (automática, no se puede modificar). Cualquier error inesperado devuelve `500` con un mensaje genérico, sin detalles internos.

### Ejemplos reales de peticiones y respuestas

Crear:

```bash
curl -X POST http://localhost:8000/entidades \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Tablet de inventario TAB-001","descripcion":"Tablet sintética de prueba manual.","estado":"activo"}'
```

```json
{"data":{"id":16,"nombre":"Tablet de inventario TAB-001","descripcion":"Tablet sintética de prueba manual.","estado":"activo","fecha_creacion":"2026-12-05T17:48:51Z"}}
```

Consultar (`GET /entidades/6`):

```json
{"data":{"id":6,"nombre":"Almacenamiento en red NAS-001","descripcion":null,"estado":"activo","fecha_creacion":"2026-03-01T09:20:00Z"}}
```

Datos inválidos (`422`):

```json
{"mensaje":"Los datos enviados no son válidos.","errores":{"nombre":["El nombre es obligatorio."],"estado":["El estado debe ser \"activo\" o \"inactivo\"."]}}
```

No encontrada (`404`):

```json
{"mensaje":"Entidad no encontrada."}
```

## Ejemplo del informe JSON (sección 2)

Generado con `python/ejemplos/activos_validos.csv` (archivo completo en `python/ejemplos/informe_ejemplo.json`):

```json
{
  "total_entidades": 15,
  "entidades_activas": 9,
  "entidades_inactivas": 6,
  "entidades_con_descripcion_faltante": 4,
  "lista_entidades_con_descripcion_faltante": [
    { "id": 3, "nombre": "Impresora láser IMP-003", "estado": "inactivo" },
    { "id": 6, "nombre": "Almacenamiento en red NAS-001", "estado": "activo" },
    { "id": 9, "nombre": "Router perimetral RTR-001", "estado": "inactivo" },
    { "id": 13, "nombre": "Impresora multifunción IMP-009", "estado": "activo" }
  ]
}
```

**Registros incorrectos:** el script revisa todas las filas y, si hay errores, los muestra **todos** con su número de línea y termina con código 1 **sin generar el informe**. Así ningún registro se omite en silencio. Por ejemplo:

```
Error: Se encontraron 2 errores en el CSV; no se generó el informe.
  - Línea 3: el estado «en reparacion» no es válido (permitidos: activo, inactivo).
  - Línea 4: el estado «ACTIVO » no es válido (permitidos: activo, inactivo).
```

Códigos de salida: `0` = correcto; `1` = error de ruta, lectura, contenido o escritura; `2` = argumentos incorrectos.

## Pruebas

| Sección | Comando | Resultado verificado |
|---------|---------|----------------------|
| 1. Laravel | `docker compose run --rm --no-deps backend php artisan test` (manual: `cd backend && php artisan test`) | 20 aprobadas |
| 2 y 5. Python | `cd python && python3 -m unittest discover -s tests -t . -v` (o `docker compose run --rm python`) | 34 aprobadas (en Docker, 33 y 1 omitida, la de permisos, porque se ejecuta como root) |
| 3 y 4. React | `cd frontend && npm test` | 22 aprobadas |
| Compilación React | `cd frontend && npm run build` | correcta |

Las pruebas de Laravel usan siempre SQLite en memoria, nunca `database.sqlite`. El detalle de casos, comandos, resultados y errores corregidos está en [docs/PRUEBAS.md](docs/PRUEBAS.md).

## Supuestos de implementación

1. **`descripcion` puede ser nula o vacía**, para que sea coherente con el requisito de detectar descripciones faltantes.
2. Una descripción **faltante** es nula, vacía o formada solo por espacios. Se aplica el mismo criterio en la API (al mostrar los datos), el informe CSV, React y el algoritmo.
3. **PUT** reemplaza el recurso completo: exige `nombre` y `estado`. `fecha_creacion` se genera al crear y se ignora si el cliente la envía.
4. La tabla no tiene `updated_at`, porque la entidad debe tener exactamente los atributos pedidos.
5. En el CSV, los encabezados pueden estar en cualquier orden y con espacios alrededor. El estado debe ser exactamente `activo` o `inactivo` (se ignoran los espacios; las mayúsculas no son válidas). `id` es un entero positivo y único, y `fecha_creacion` usa el formato ISO 8601. Las líneas totalmente vacías las omite el módulo `csv`.
6. Un CSV **solo con encabezados** genera un informe con contadores en 0 y un aviso. Un archivo **completamente vacío** es un error.
7. En el algoritmo, si hay menos de tres descripciones con texto, las faltantes (longitud 0) completan el resultado en su orden original.
8. CORS solo permite el servidor de desarrollo de React (`http://localhost:5173` y `http://127.0.0.1:5173`).

## Limitaciones conocidas

- `php artisan serve` (o el servidor integrado de PHP en Docker) es un servidor de **desarrollo**, no apto para producción.
- `backend/.env.example` tiene `APP_DEBUG=true` para desarrollo local. Las respuestas de la API no muestran detalles internos, pero en un despliegue real debe ser `false`.
- No hay paginación, autenticación ni límite de peticiones, porque no se piden.
- El dashboard usa enlaces internos (`#resumen` y `#inventario`) en lugar de un enrutador. La sección seleccionada se marca al hacer clic, no al desplazarse.
- La prueba de «error de lectura por permisos» se omite al ejecutarse como root (Docker).

## Evidencias de funcionamiento

Capturas reales del navegador integrado de Claude Desktop (más detalles en [docs/PRUEBAS.md](docs/PRUEBAS.md)):

| 375 px | 768 px |
|--------|--------|
| ![Dashboard a 375 px](docs/capturas/dashboard-375.jpg) | ![Dashboard a 768 px](docs/capturas/dashboard-768.jpg) |

| 1024 px | 1440 px con el filtro «Inactivos» |
|---------|-----------------------------------|
| ![Dashboard a 1024 px](docs/capturas/dashboard-1024.jpg) | ![Dashboard a 1440 px](docs/capturas/dashboard-1440-filtro-inactivos.jpg) |

## Solución de problemas comunes

| Problema | Solución |
|----------|----------|
| `Cannot connect to the Docker daemon` | Abre Docker Desktop y espera a que indique que está en ejecución. |
| `port is already allocated` (8000 o 5173) | Cierra el proceso que usa el puerto o define otro: `BACKEND_PORT=8080 FRONTEND_PORT=5174 docker compose up`. |
| La API responde 500 con «no such table» | Ejecuta las migraciones: `docker compose exec backend php artisan migrate --seed` (manual: `php artisan migrate --seed`). |
| `could not find driver` (instalación manual) | Instala o activa la extensión `pdo_sqlite` de PHP. |
| React muestra «No se pudo conectar con el origen de datos» en modo API | Comprueba que la API está en marcha y que `VITE_API_URL` apunta a ella, sin barra final. |
| El modo API devuelve un error de CORS | Abre React en `http://localhost:5173` o `http://127.0.0.1:5173`, que son los orígenes permitidos (`CORS_ALLOWED_ORIGINS` en `backend/.env`). |
| `npm ci` falla con otra versión de Node | Usa Node 20.19, 22.12 o superior. |

## Documentación adicional

- [docs/EVALUACION.md](docs/EVALUACION.md): matriz de cumplimiento de cada requisito.
- [docs/PRUEBAS.md](docs/PRUEBAS.md): casos, comandos, resultados reales y errores corregidos.
- [docs/PROGRESO.md](docs/PROGRESO.md): decisiones y avance por fases.
- [docs/GUIA_DEFENSA_TECNICA.md](docs/GUIA_DEFENSA_TECNICA.md): guía para explicar el proyecto en una entrevista.
- [docs/USO_DE_IA.md](docs/USO_DE_IA.md): registro completo de prompts, modelos y herramientas de IA.

## Prompts, modelos y herramientas de inteligencia artificial utilizados

La empresa permite el uso de IA y pide documentarlo. En resumen:

- **ChatGPT (GPT-6.2):** preparó el prompt maestro y propuso la estructura inicial. No escribió código del repositorio.
- **Claude Code** (app de escritorio Claude, suscripción Claude Pro) con el modelo **Claude Opus 5.5** (`claude-opus-5-5`, esfuerzo Medio, confirmado por el usuario): diagnóstico, plan, implementación, pruebas, auditoría y documentación. Fue la única IA que implementó y modificó el código.
- **Codex:** supervisó las aprobaciones de las acciones de Claude Code, probó los filtros del dashboard en Claude Desktop e hizo una revisión de entrega de solo lectura, con las pruebas de Python y React. No modificó el repositorio.
- **Herramientas:** terminal y edición de archivos de Claude Code, navegador integrado de Claude Desktop (verificación visual y capturas), Docker y Skills locales de listas de comprobación.
- **Participación humana:** redacción del prompt maestro con ayuda de ChatGPT, autorización del plan y decisión de conservar la base local tras el incidente E10.

Registro completo, con cada prompt, fecha, resultado y correcciones: [docs/USO_DE_IA.md](docs/USO_DE_IA.md). El prompt maestro íntegro está en [docs/prompts/01-prompt-maestro.md](docs/prompts/01-prompt-maestro.md).
