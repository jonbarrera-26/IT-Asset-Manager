# Pruebas

Todas las pruebas de este documento se ejecutaron realmente; se indica la fecha y el resultado obtenido. Lo que no se ejecutó figura en «Pruebas pendientes».

Fecha de ejecución de todas las pruebas: 2026-12-05 (macOS, Docker Desktop 29.7.2).

## Sección 1. API Laravel

### Pruebas automatizadas (PHPUnit, SQLite en memoria)

Comando:

```bash
docker compose run --rm --no-deps backend php artisan test
```

Resultado: **20 pruebas aprobadas (71 aserciones)**. 18 son propias, en `backend/tests/Feature/EntidadApiTest.php`; las 2 restantes son los ejemplos de Laravel.

| Caso | Prueba | Resultado |
|------|--------|-----------|
| Consulta de todas las entidades | `test_lista_todas_las_entidades` | Aprobada |
| Rutas con y sin `/api` | `test_las_rutas_con_prefijo_api_devuelven_lo_mismo` | Aprobada |
| Consulta por ID | `test_consulta_una_entidad_por_id` | Aprobada |
| ID inexistente (404) | `test_consultar_un_id_inexistente_devuelve_404` | Aprobada |
| ID no numérico (404) | `test_un_id_no_numerico_devuelve_404` | Aprobada |
| Creación válida (201) | `test_crea_una_entidad_valida` | Aprobada |
| Creación con descripción nula o vacía | `test_crea_una_entidad_sin_descripcion` | Aprobada |
| Creación inválida (422) | `test_crear_con_datos_invalidos_devuelve_422`, `test_crear_sin_campos_obligatorios_devuelve_422` | Aprobada |
| El cliente no puede fijar `fecha_creacion` | `test_el_cliente_no_puede_fijar_la_fecha_de_creacion` | Aprobada |
| Actualización válida (200) | `test_actualiza_una_entidad_valida` | Aprobada |
| Actualización inválida (422) | `test_actualizar_con_datos_invalidos_devuelve_422` | Aprobada |
| Actualización de ID inexistente (404) | `test_actualizar_un_id_inexistente_devuelve_404` | Aprobada |
| Persistencia de `fecha_creacion` | `test_la_fecha_de_creacion_se_conserva_al_actualizar` | Aprobada |
| Eliminación (204) | `test_elimina_una_entidad` | Aprobada |
| Eliminación de ID inexistente (404) | `test_eliminar_un_id_inexistente_devuelve_404` | Aprobada |
| Error inesperado (500) sin detalles internos | `test_un_error_inesperado_devuelve_500_sin_detalles_internos` | Aprobada |
| Seeder coherente con el JSON de React | `test_los_datos_del_seeder_coinciden_con_el_json_del_frontend` | Aprobada |

### Prueba manual con el servidor real

Por la indicación recibida en la supervisión de aprobaciones (P3 en `docs/USO_DE_IA.md`), la prueba manual usó una base SQLite separada y descartable (`/tmp/prueba_api.sqlite` dentro del contenedor, que se borra al detenerlo) y el puerto publicado solo en `127.0.0.1`. Se comprobó con `shasum` que `backend/database/database.sqlite` no cambió.

```bash
docker compose run -d --rm --no-deps --name iam-prueba-api \
  -p 127.0.0.1:8000:8000 -e DB_DATABASE=/tmp/prueba_api.sqlite backend
```

| Petición | Código obtenido | Observación |
|----------|-----------------|-------------|
| `GET /entidades` | 200 | 15 registros |
| `GET /entidades/6` | 200 | `descripcion: null` |
| `GET /api/entidades/999` | 404 | `{"mensaje":"Entidad no encontrada."}` |
| `POST /entidades` válido | 201 | id 16, `fecha_creacion` generada |
| `POST /entidades` inválido | 422 | errores de `nombre` y `estado` |
| `PUT /entidades/16` (enviando otra `fecha_creacion`) | 200 | `fecha_creacion` sin cambios |
| `DELETE /entidades/16` | 204 | |
| `GET /entidades/16` después de borrar | 404 | |
| `PATCH /entidades/1` | 405 | mensaje genérico en JSON |
| CORS desde `http://localhost:5173` | permitido | cabecera `Access-Control-Allow-Origin` presente |
| CORS desde otro origen | rechazado | sin cabecera |

## Sección 2. Informe CSV con Python

Comandos (desde `python/`):

```bash
python3 -m unittest discover -s tests -t . -v      # Python 3.9.6 local
docker compose run --rm python                     # Python 3.12 en Docker (desde la raíz)
```

Resultado: **22 pruebas aprobadas con Python 3.9.6**. Con Python 3.12 en Docker: **21 aprobadas y 1 omitida**. La omitida es `test_error_de_lectura_del_sistema_operativo`, porque el contenedor se ejecuta como root y root puede leer un archivo sin permisos; con Python 3.9.6 local sí se ejecutó y se aprobó.

| Caso pedido | Prueba(s) | Resultado |
|-------------|-----------|-----------|
| CSV válido | `test_csv_valido_genera_el_informe_esperado` | Aprobada |
| Archivo inexistente | `test_archivo_inexistente` | Aprobada |
| Validación de la ruta | `test_ruta_vacia`, `test_ruta_que_es_una_carpeta`, `test_extension_distinta_de_csv` | Aprobada |
| CSV sin registros | `test_csv_sin_registros_genera_informe_en_cero_con_aviso` | Aprobada |
| Archivo vacío | `test_archivo_completamente_vacio` | Aprobada |
| Encabezados incorrectos | `test_encabezados_incorrectos`, `test_falta_una_columna` | Aprobada |
| Estructura de filas | `test_filas_con_columnas_de_menos_o_de_mas`, `test_id_no_numerico_repetido_nombre_vacio_y_fecha_invalida` | Aprobada |
| Estados inválidos | `test_estados_invalidos_se_informan_todos_con_su_linea` | Aprobada |
| Descripciones faltantes | `test_detecta_descripciones_nulas_vacias_o_con_espacios`, `test_el_informe_lista_solo_las_descripciones_faltantes` | Aprobada |
| Generación correcta del JSON | `test_el_json_generado_tiene_las_claves_y_tipos_correctos` | Aprobada |
| UTF-8 con BOM | `test_acepta_utf8_con_bom` | Aprobada |
| Errores de lectura | `test_archivo_que_no_es_utf8`, `test_error_de_lectura_del_sistema_operativo` | Aprobada (la segunda, omitida en Docker) |
| Argumentos (argparse) | `test_sin_argumentos_argparse_termina_con_codigo_2` | Aprobada |
| Coherencia CSV y JSON de React | `test_csv_y_json_del_frontend_tienen_los_mismos_activos` | Aprobada |

Ejecución manual del script:

| Comando | Código de salida | Resultado |
|---------|------------------|-----------|
| `python3 reportes/generar_informe.py ejemplos/activos_validos.csv --salida ejemplos/informe_ejemplo.json` | 0 | 15 entidades: 9 activas, 6 inactivas y 4 con descripción faltante (ids 3, 6, 9 y 13) |
| `python3 reportes/generar_informe.py ejemplos/invalido_estados.csv` | 1 | 2 errores con su número de línea; no se genera el informe |
| `python3 reportes/generar_informe.py ejemplos/invalido_estructura.csv` | 1 | «Línea 3: tiene menos columnas de las esperadas.» |
| `python3 reportes/generar_informe.py ejemplos/invalido_encabezados.csv` | 1 | muestra los encabezados esperados y los encontrados |
| `python3 reportes/generar_informe.py ejemplos/vacio_solo_encabezados.csv` | 0 | aviso en stderr e informe con contadores en 0 |

## Secciones 3 y 4. React y panel con CSS

### Pruebas automatizadas (Vitest + Testing Library, jsdom)

```bash
cd frontend
npm test          # vitest run
npm run build     # compilación de producción
```

Resultado: **22 pruebas aprobadas en 3 archivos**. `npm run build` terminó sin errores (Vite 8.4.1).

| Caso pedido | Prueba(s) | Resultado |
|-------------|-----------|-----------|
| Carga del JSON | `muestra el indicador de carga y luego los activos del JSON estático` (comprueba la llamada a `/data/activos.json`) | Aprobada |
| Renderizado de entidades | `renderiza nombre, estado, descripción y el texto de descripción faltante` | Aprobada |
| Filtro activo, inactivo y todos | `filtra por activos, inactivos y vuelve a mostrar todos` | Aprobada |
| Ausencia de resultados | `muestra un mensaje cuando el filtro no tiene resultados`, `muestra el mensaje vacío si el JSON no contiene activos` | Aprobada |
| Manejo de errores | `muestra un error si el servidor responde con un código de error`, `muestra un error de conexión y permite reintentar con éxito`, `muestra un error si la respuesta no tiene el formato esperado` | Aprobada |
| Contadores | `muestra los contadores en los botones del filtro`, `muestra las tarjetas de indicadores con los contadores` | Aprobada |
| Formato de la API de Laravel | `acepta el formato de la API de Laravel ({ data: [...] })` | Aprobada |
| Estructura del panel | `tiene encabezado, navegación y contenido principal` | Aprobada |
| Navegación seleccionada | `marca como seleccionado el elemento de navegación pulsado` | Aprobada |
| Funciones de filtrado y conteo | 9 pruebas en `activos.test.js` | Aprobada |
| Compilación de producción | `npm run build` | Aprobada |

### Verificación visual en el navegador integrado de Claude Desktop

Servidor de desarrollo: `npm --prefix frontend run dev -- --host 127.0.0.1 --port 5173`. Se midió `document.documentElement.scrollWidth` frente a `clientWidth` en cada ancho.

| Ancho | Desbordamiento horizontal | Columnas del panel | Indicadores | Lista | Captura real |
|-------|---------------------------|--------------------|-------------|-------|--------------|
| 375 px | No (375 = 375) | 1 (navegación horizontal) | 2 x 2 | 1 columna | `docs/capturas/dashboard-375.jpg` |
| 768 px | No (768 = 768) | 200 px + contenido | 2 x 2 | 1 columna | `docs/capturas/dashboard-768.jpg` |
| 1024 px | No (1024 = 1024) | 240 px + contenido | 4 | 2 columnas | `docs/capturas/dashboard-1024.jpg` |
| 1440 px | No (1440 = 1440) | 240 px + contenido | 4 | 3 columnas | `docs/capturas/dashboard-1440-filtro-inactivos.jpg` |

Comprobaciones de interacción, hechas en la interfaz real:

- Filtro «Inactivos» a 1440 px: 6 tarjetas, todas con la etiqueta «Inactivo»; `aria-pressed="true"` solo en ese botón; el texto muestra «Mostrando 6 de 15 activos».
- Teclado: el primer Tab enfoca «Saltar al contenido», visible y con un contorno de 3 px. En la barra lateral el contorno es #8fb0ff. Enter sobre «Inventario» cambia el hash a `#inventario` y mueve `aria-current="location"` a ese enlace.
- Hover sobre una tarjeta: el borde pasa de #d5dbe3 a #1f4fd1.
- Barra lateral fija (sticky): con 301 px de desplazamiento, la navegación sigue visible a 16 px del borde superior.
- Consola del navegador: sin errores ni avisos. Solo aparecen los mensajes informativos de Vite y React DevTools.

### Contraste de colores (WCAG 2.1, calculado con la fórmula de luminancia relativa)

Todos los pares de texto o fondo usados superan 4,5:1 (nivel AA). El menor es «texto suave / fondo», con 6,92:1; el mayor, «texto / superficie», con 15,65:1. Los estados: activo 6,68:1 e inactivo 7,04:1. El contorno de foco: 6,21:1 sobre el fondo claro y 6,79:1 sobre la barra lateral.

## Sección 5. Desafío algorítmico

```bash
cd python
python3 -m unittest discover -s tests -t . -v   # incluye test_top_descripciones.py
python3 -m algoritmos.top_descripciones           # demostración con el CSV de ejemplo
```

Resultado: **12 pruebas aprobadas** en `python/tests/test_top_descripciones.py`. Con las de la sección 2 suman 34: todas aprobadas con Python 3.9.6, y 33 aprobadas y 1 omitida con Python 3.12 en Docker (la de permisos explicada en la sección 2).

| Escenario pedido | Prueba | Resultado |
|------------------|--------|-----------|
| Lista vacía | `test_lista_vacia` | Aprobada |
| Una entidad | `test_una_entidad` | Aprobada |
| Dos entidades | `test_dos_entidades_ordenadas_de_mayor_a_menor` | Aprobada |
| Tres entidades | `test_tres_entidades` | Aprobada |
| Más de tres | `test_mas_de_tres_entidades_devuelve_solo_tres` | Aprobada |
| Descripciones nulas o vacías | `test_descripciones_nulas_vacias_o_con_espacios_miden_cero`, `test_las_descripciones_faltantes_quedan_al_final`, `test_solo_descripciones_faltantes` | Aprobada |
| No modifica la lista original | `test_no_modifica_la_lista_original` | Aprobada |
| Empates en orden original | `test_empates_mantienen_el_orden_original` | Aprobada |
| Datos de ejemplo | `test_con_los_activos_del_csv_de_ejemplo` | Aprobada |
| Ejemplo del docstring (doctest) | `test_el_ejemplo_del_docstring_es_correcto` | Aprobada |

Demostración con el CSV de ejemplo: 1.º id 4 (170 caracteres), 2.º id 14 (134) y 3.º id 1 (92).

## Verificación de la instalación documentada (desde cero)

Se clonó el repositorio en una carpeta temporal, sin `.env`, `vendor/` ni `node_modules/`, y se siguió el README:

```bash
git clone ~/IT-Asset-Manager verificacion && cd verificacion
docker compose -p iam-verificacion up --build -d
```

| Comprobación | Resultado |
|--------------|-----------|
| Backend: `composer install`, `.env`, `APP_KEY`, migraciones y seeder automáticos | Contenedor `healthy` |
| `GET http://127.0.0.1:8000/entidades` | 200, 15 registros |
| `http://127.0.0.1:5173/` y `/data/activos.json` | 200 y 200 |
| Puertos publicados | `127.0.0.1:8000` y `127.0.0.1:5173` (solo local) |
| `docker compose exec backend php artisan test` | 20 aprobadas |
| `docker compose run --rm python` | 34 ejecutadas: 33 aprobadas y 1 omitida (root) |
| `docker compose exec frontend npm test` | 22 aprobadas |
| `docker compose exec frontend npm run build` | Correcta |
| Script de informe en el contenedor `python` | «Informe generado en salida/informe.json (15 entidades).» |
| Modo opcional `VITE_API_URL=http://localhost:8000` (navegador) | El encabezado indica «API Laravel»; 15 activos; `GET http://localhost:8000/entidades → 200` (CORS correcto) |
| Error real con la API detenida | Mensaje «No se pudo conectar con el origen de datos.» y botón «Reintentar» (captura `docs/capturas/error-api-detenida.jpg`) |
| «Reintentar» con la API ya arrancada | Vuelve a mostrar «Mostrando 15 de 15 activos» |

Observación: en el modo de desarrollo, la primera petición aparece como `ERR_ABORTED`. Es lo esperado, porque `StrictMode` ejecuta el efecto dos veces y el `AbortController` cancela la primera; la segunda responde 200. En la compilación de producción no ocurre.

El entorno de verificación se eliminó después con `docker compose -p iam-verificacion down -v`.

## Persistencia de datos en Docker (correcciones finales, P5)

**Cambio:** `backend/docker-entrypoint.sh` comprueba si la tabla `entidades` existe **antes** de migrar y solo ejecuta el seeder si no existía. Antes se ejecutaba en cada arranque y revertía los cambios (E11).

**Procedimiento:** se montó una carpeta temporal del Mac en el contenedor con un archivo de Compose adicional, solo para la prueba y fuera del repositorio. Se usó un proyecto Compose aparte (`-p iam-persistencia`), dos bases temporales distintas y un script de verificación. `backend/database/database.sqlite` no se usó en ningún momento.

```bash
DB_DATABASE=/bd_pruebas/persistente.sqlite docker compose -p iam-persistencia \
  -f docker-compose.yml -f compose.pruebas.yml up -d backend
```

| Paso | Acción | Log del contenedor | Resultado real |
|------|--------|--------------------|----------------|
| A1 | Primer arranque con la base `persistente.sqlite` nueva | «Base de datos nueva: se cargan los 15 activos de ejemplo.» | 15 activos; id 2 `activo`; id 3 existe |
| A2 | `PUT /entidades/2` (estado `inactivo` y nueva descripción) y `DELETE /entidades/3` | | 200 y 204; quedan 14 activos |
| A3 | `docker compose restart backend` | «Base de datos existente: se conservan sus datos (no se ejecuta el seeder).» | 14 activos; id 2 `inactivo` / «Editado en la prueba de persistencia.»; id 3 no existe |
| A4 | `docker compose up -d --force-recreate backend` (contenedor nuevo, misma base) | «Base de datos existente: …» | Igual que A3; `GET /entidades/3` → 404 |
| B | Arranque limpio con otra base temporal, `limpia.sqlite` | «Base de datos nueva: se cargan los 15 activos de ejemplo.» | 15 activos con los valores originales |

Después se eliminaron los contenedores y las dos bases temporales. El checksum de `backend/database/database.sqlite` coincidió antes y después de la prueba.

### Repetición de las pruebas tras las correcciones

| Conjunto | Comando | Resultado |
|----------|---------|-----------|
| Laravel | `docker compose run --rm --no-deps backend php artisan test` | 20 aprobadas (71 aserciones) |
| Python 3.9.6 (macOS) | `cd python && python3 -m unittest discover -s tests -t .` | 34 aprobadas |
| Python 3.12 (Docker) | `docker compose run --rm python` | 34 ejecutadas: 33 aprobadas y 1 omitida (root) |
| React | `cd frontend && npm test` | 22 aprobadas |
| Compilación | `cd frontend && npm run build` | Correcta |
| Script de arranque | `sh -n backend/docker-entrypoint.sh` | Sintaxis correcta |

## Errores encontrados y correcciones

| # | Error | Causa | Corrección |
|---|-------|-------|------------|
| E1 | `php artisan install:api` instaló Sanctum (autenticación por tokens). | El comando de Laravel añade Sanctum por defecto. | Se eliminó con `composer remove laravel/sanctum` junto con su migración y su configuración: la evaluación no pide autenticación. |
| E2 | Con `DB_DATABASE` apuntando a la base de prueba, la API respondía 500 («no such table: entidades»). | `php artisan serve` no transmite esa variable a sus procesos, así que el servidor consultaba `database.sqlite`. La respuesta 500 fue genérica y no expuso detalles. | El contenedor arranca el servidor integrado de PHP con el enrutador de Laravel, que hereda el entorno. |
| E3 | Tras el cambio anterior, PHP mostraba en la respuesta un aviso con rutas internas. | El enrutador de Laravel debe ejecutarse desde `public/` y PHP tenía activado `display_errors`. | Se ejecuta desde `public/` y con `display_errors=stderr`. |
| E4 | El mensaje decía «Se encontraron 1 errores». | Plural fijo. | Se distingue entre singular y plural. |
| E5 | Una prueba no podía leer el JSON con `readFileSync(new URL(..., import.meta.url))`. | En jsdom, `import.meta.url` no es una ruta `file://`. | El JSON se importa con `import`, que Vite admite. |
| E6 | El nombre accesible de los botones del filtro era «Todos15». | No había espacio entre el texto y el contador. | Se añadió un espacio; ahora se lee «Todos 15». |
| E7 | A 768 px las tarjetas de indicadores quedaban en 3 + 1. | `auto-fit` colocaba 3 columnas. | 4 columnas en computadoras y 2 x 2 en tablets y celulares. |
| E8 | Al bajar al inventario, la navegación lateral salía de la vista. | La lista de enlaces no era fija. | `position: sticky` en tablet y escritorio. |
| E9 | Al ejecutar las pruebas con `-v`, doctest imprimía su propio informe en la salida. | `doctest.testmod` lee `-v` de `sys.argv`. | Se llama con `verbose=False`. |
| E10 | **Incidente:** `docker compose run backend php artisan test` modificó `backend/database/database.sqlite`, que se había pedido conservar (P3). | Al añadir `DB_DATABASE` al servicio de Compose, Docker deja esa variable en `$_SERVER`, que Laravel lee antes que `$_ENV`. `<env force="true">` de PHPUnit no cambia `$_SERVER`, así que `RefreshDatabase` ejecutó `migrate:fresh` sobre el archivo real. El checksum guardado antes no coincidió. | `phpunit.xml` fija también `<server name="DB_DATABASE" value=":memory:" force="true"/>` (y lo mismo para `DB_CONNECTION` y `DB_URL`). Se verificó con una base señuelo: md5 idéntico antes y después de las 20 pruebas. Estado actual del archivo: las 9 tablas originales de Laravel, vacías, y la tabla `entidades`, vacía, con su migración registrada. El archivo original procedía solo de las migraciones de `create-project`, pero no puede demostrarse que no tuviera filas. El 2026-12-05 el usuario decidió dejarlo como está. |
| E11 | Cada arranque con Docker ejecutaba el seeder, así que las ediciones de los activos 1 a 15 se revertían y los eliminados reaparecían. | `db:seed` se ejecutaba siempre, y el seeder restaura los 15 activos (`findOrNew` + `forceFill`). | El seeder solo se ejecuta si la tabla `entidades` no existía antes de migrar. Verificado con bases temporales (ver «Persistencia de datos en Docker»). |

## Pruebas pendientes

- Instalación manual de Laravel sin Docker: no se ejecutó en ningún sistema, porque PHP y Composer no se instalaron en macOS por decisión del proyecto. Los comandos documentados son los mismos que ejecuta `docker-entrypoint.sh`, salvo `php artisan serve`.
- Instalación manual en Windows y Linux: no se probó. React y Python sí se ejecutaron sin Docker en macOS (`npm ci`/`npm test`/`npm run build` y `python3` 3.9.6).
- Prueba con lectores de pantalla reales (VoiceOver o NVDA): no ejecutada. Se verificaron los roles y nombres accesibles con Testing Library y con el árbol de accesibilidad del navegador.
