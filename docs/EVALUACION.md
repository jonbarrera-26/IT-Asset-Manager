# Matriz de cumplimiento

Relaciona cada requisito del enunciado ([docs/prompts/01-prompt-maestro.md](prompts/01-prompt-maestro.md)) con su implementación y su validación. Los resultados son los de las ejecuciones reales del 2026-12-05, detalladas en [PRUEBAS.md](PRUEBAS.md).

Estados: **Aprobado** (validado con evidencia), **Pendiente** (falta algo) y **No ejecutado** (no se pudo validar).

## Sección 1. Back-End con PHP y Laravel

| Requisito | Archivo | Validación | Resultado real | Estado |
|-----------|---------|------------|----------------|--------|
| Atributos exactos: id, nombre, descripcion, estado (enum), fecha_creacion | `backend/database/migrations/2026_12_05_073156_create_entidades_table.php`, `app/Models/Entidad.php` | Migración aplicada y respuesta JSON con esas 5 claves | `assertJsonStructure` y prueba manual con curl | Aprobado |
| GET /entidades | `routes/api.php`, `EntidadController@index` | `test_lista_todas_las_entidades` y curl | 200, 15 registros | Aprobado |
| GET /entidades/{id} | `EntidadController@show` | `test_consulta_una_entidad_por_id` y curl | 200 | Aprobado |
| POST /entidades | `EntidadController@store` | `test_crea_una_entidad_valida` y curl | 201 | Aprobado |
| PUT /entidades/{id} | `EntidadController@update` | `test_actualiza_una_entidad_valida` y curl | 200 | Aprobado |
| DELETE /entidades/{id} | `EntidadController@destroy` | `test_elimina_una_entidad` y curl | 204 | Aprobado |
| Rutas sin prefijo /api, además de /api | `bootstrap/app.php` (`then:`) | `test_las_rutas_con_prefijo_api_devuelven_lo_mismo` | Respuestas idénticas | Aprobado |
| Modelo Eloquent | `app/Models/Entidad.php` | Pruebas de la API | Correcto | Aprobado |
| Migraciones | `database/migrations/` | `migrate` desde cero en el clon limpio | Correcto | Aprobado |
| Controlador RESTful | `app/Http/Controllers/EntidadController.php` | Pruebas de la API | Correcto | Aprobado |
| Validación con Form Requests | `app/Http/Requests/StoreEntidadRequest.php`, `UpdateEntidadRequest.php` | Pruebas de 422 | Errores por campo en español | Aprobado |
| Seeders con datos de ejemplo | `database/seeders/EntidadSeeder.php` | `db:seed` en el clon limpio y prueba de coherencia | 15 activos iguales al JSON | Aprobado |
| Manejo de excepciones y JSON consistente | `bootstrap/app.php`, `app/Http/Resources/EntidadResource.php` | Pruebas de 404, 422 y 500; 405 con curl | `{"data": ...}` o `{"mensaje": ...}` | Aprobado |
| Códigos 200, 201, 204, 404, 422 y 500 | Controlador y `bootstrap/app.php` | 18 pruebas propias | Todos los códigos comprobados | Aprobado |
| Descripciones nulas o vacías permitidas (supuesto documentado) | `StoreEntidadRequest`, migración | `test_crea_una_entidad_sin_descripcion` | 201 | Aprobado |
| fecha_creacion automática y conservada al actualizar | Modelo (`CREATED_AT`, `UPDATED_AT = null`, `$fillable`) | `test_la_fecha_de_creacion_se_conserva_al_actualizar`, `test_el_cliente_no_puede_fijar_la_fecha_de_creacion` | Se conserva aunque el cliente envíe otra | Aprobado |
| SQLite como base predeterminada | `backend/.env.example` (`DB_CONNECTION=sqlite`) | Arranque con Docker | Correcto | Aprobado |
| Sin información sensible en los errores | `bootstrap/app.php`, `docker-entrypoint.sh` (`display_errors=stderr`) | `test_un_error_inesperado_devuelve_500_sin_detalles_internos` | Mensaje genérico, sin rutas ni SQL | Aprobado |
| Pruebas automatizadas de endpoints | `tests/Feature/EntidadApiTest.php` | `php artisan test` | 20 aprobadas | Aprobado |

## Sección 2. Back-End con Python

| Requisito | Archivo | Validación | Resultado real | Estado |
|-----------|---------|------------|----------------|--------|
| Recibe la ruta de un CSV y genera un informe JSON | `python/reportes/generar_informe.py` | `test_csv_valido_genera_el_informe_esperado` y ejecución manual | Informe correcto | Aprobado |
| Total, activas, inactivas, con descripción faltante y su lista | `generar_informe()` | Prueba y `python/ejemplos/informe_ejemplo.json` | 15 / 9 / 6 / 4, ids 3, 6, 9 y 13 | Aprobado |
| Validación de existencia y de ruta | `validar_ruta_entrada()` | `test_archivo_inexistente`, `test_ruta_vacia`, `test_ruta_que_es_una_carpeta`, `test_extension_distinta_de_csv` | Error claro, código 1 | Aprobado |
| Validación de encabezados y estructura | `leer_entidades()`, `_validar_fila()` | `test_encabezados_incorrectos`, `test_falta_una_columna`, `test_filas_con_columnas_de_menos_o_de_mas` | Error con número de línea | Aprobado |
| Validación de estados permitidos | `_validar_fila()` | `test_estados_invalidos_se_informan_todos_con_su_linea` | Todos los errores listados | Aprobado |
| Archivos vacíos | `leer_entidades()`, `main()` | `test_archivo_completamente_vacio`, `test_csv_sin_registros_genera_informe_en_cero_con_aviso` | Error o informe en 0 con aviso | Aprobado |
| Errores de lectura | `leer_entidades()` | `test_archivo_que_no_es_utf8`, `test_error_de_lectura_del_sistema_operativo` | Mensajes controlados | Aprobado (la de permisos se omite como root en Docker) |
| UTF-8 y UTF-8 con BOM | `encoding="utf-8-sig"` | `test_acepta_utf8_con_bom` | Correcto | Aprobado |
| Descripciones nulas, vacías o solo con espacios | `descripcion_faltante()` | `test_detecta_descripciones_nulas_vacias_o_con_espacios` | Correcto | Aprobado |
| argparse | `crear_parser()` | `test_sin_argumentos_argparse_termina_con_codigo_2` y `--help` | Correcto | Aprobado |
| Informe en un archivo de salida | `escribir_informe()` | `test_el_json_generado_tiene_las_claves_y_tipos_correctos`, `test_salida_que_es_una_carpeta` | Correcto | Aprobado |
| Pruebas con unittest | `python/tests/test_generar_informe.py` | `python3 -m unittest discover -s tests -t . -v` | 22 aprobadas (3.9.6) | Aprobado |
| Solo biblioteca estándar | Imports del script | Revisión del código | Sin dependencias externas | Aprobado |
| CSV de ejemplo válidos e inválidos | `python/ejemplos/` | Usados en las pruebas | 2 válidos, 3 inválidos y 2 vacíos | Aprobado |
| Comportamiento documentado ante registros incorrectos, sin omitirlos | Docstring del script y README | `test_estados_invalidos_...` comprueba que no se genera el informe | Correcto | Aprobado |

## Sección 3. Front-End con React

| Requisito | Archivo | Validación | Resultado real | Estado |
|-----------|---------|------------|----------------|--------|
| React con JavaScript y Vite | `frontend/package.json`, `vite.config.js` | `npm run build` | Correcto | Aprobado |
| Componente que lista activos | `src/componentes/InventarioActivos.jsx`, `ListaActivos.jsx`, `TarjetaActivo.jsx` | Pruebas de renderizado y navegador | 15 tarjetas | Aprobado |
| fetch desde un JSON estático que simula la API | `src/servicios/obtenerActivos.js`, `public/data/activos.json` | Prueba (`/data/activos.json`) y navegador | Correcto | Aprobado |
| useState y useEffect | `InventarioActivos.jsx` | Revisión del código y pruebas | Correcto | Aprobado |
| Filtro activo, inactivo y todos | `FiltroEstado.jsx`, `utilidades/activos.js` | `filtra por activos, inactivos y vuelve a mostrar todos` y navegador a 1440 px | 9 / 6 / 15 | Aprobado |
| CSS responsive | `src/estilos/base.css`, `dashboard.css` | Navegador a 375, 768, 1024 y 1440 px | Sin desbordamiento | Aprobado |
| Indicador de carga | `EstadoCarga.jsx` | Prueba de carga | `role="status"` | Aprobado |
| Manejo de errores | `MensajeError.jsx`, `obtenerActivos.js` | 3 pruebas y navegador con la API detenida | Mensaje y «Reintentar» funcionan | Aprobado |
| Mensaje sin resultados | `ListaActivos.jsx` | 2 pruebas | Correcto | Aprobado |
| Contadores | `FiltroEstado.jsx`, `TarjetaIndicador.jsx` | 2 pruebas | 15 / 9 / 6 / 4 | Aprobado |
| Componentes reutilizables | `src/componentes/` | Revisión | 10 componentes | Aprobado |
| Etiquetas visuales de estado | `EtiquetaEstado.jsx` | Navegador y contraste | Color, punto y texto | Aprobado |
| Accesibilidad básica | Roles, `aria-pressed`, `aria-current`, `aria-live`, enlace para saltar al contenido | Pruebas por rol y teclado en el navegador | Correcto | Aprobado (sin lector de pantalla real) |
| Pruebas de filtrado y renderizado | `src/pruebas/` | `npm test` | 22 aprobadas | Aprobado |
| JSON estático como modo predeterminado | `obtenerActivos.js` | Navegador sin `VITE_API_URL` | «JSON estático (simulación de API)» | Aprobado |
| Modo opcional con la API real (`VITE_API_URL`) | `obtenerActivos.js`, `config/cors.php` | Navegador con el clon en Docker | «API Laravel», 15 activos | Aprobado |
| Sin TypeScript, Tailwind ni bibliotecas visuales | `package.json` | Revisión | Solo React y React DOM en tiempo de ejecución | Aprobado |

## Sección 4. Panel de control con CSS

| Requisito | Archivo | Validación | Resultado real | Estado |
|-----------|---------|------------|----------------|--------|
| Encabezado | `Encabezado.jsx` | `tiene encabezado, navegación y contenido principal` | Correcto | Aprobado |
| Barra lateral de navegación | `BarraLateral.jsx` | Prueba y navegador | Correcto | Aprobado |
| Área principal | `App.jsx` (`main`) | Prueba | Correcto | Aprobado |
| Tarjetas de indicadores | `TarjetaIndicador.jsx` | `muestra las tarjetas de indicadores con los contadores` | 15 / 9 / 6 / 4 | Aprobado |
| Listado y filtros por estado | `InventarioActivos.jsx` | Pruebas y navegador | Correcto | Aprobado |
| CSS Grid o Flexbox | `dashboard.css` (Grid en el panel, indicadores y lista; Flexbox en componentes) | Estilos medidos en el navegador | Correcto | Aprobado |
| Diseño para computadora, tablet y celular con media queries | `dashboard.css` (`max-width: 1023px`, `max-width: 767px`) | Navegador a 375, 768, 1024 y 1440 px con capturas | Correcto | Aprobado |
| Estados hover y active | `base.css`, `dashboard.css` | Hover medido en el navegador (cambio de borde) | Correcto | Aprobado |
| Elemento de navegación seleccionado | `aria-current` y estilos | Prueba y navegador (Enter sobre «Inventario») | Correcto | Aprobado |
| focus-visible para teclado | `base.css`, `dashboard.css` | Tab en el navegador: contorno de 3 px | Correcto | Aprobado |
| Contraste adecuado | Variables de `base.css` | Cálculo WCAG de 13 pares | Todos ≥ 6,21:1 (AA) | Aprobado |
| Sin desbordamiento horizontal | `minmax(0, 1fr)`, `overflow-wrap`, `min()` | `scrollWidth == clientWidth` en los 4 anchos | Correcto | Aprobado |
| Sin animaciones excesivas | Solo transiciones de 150 ms y el indicador de carga; `prefers-reduced-motion` | Revisión | Correcto | Aprobado |

## Sección 5. Desafío algorítmico

| Requisito | Archivo | Validación | Resultado real | Estado |
|-----------|---------|------------|----------------|--------|
| Top 3 de descripciones más largas, de mayor a menor | `python/algoritmos/top_descripciones.py` | `test_tres_entidades`, `test_mas_de_tres_entidades_devuelve_solo_tres` | Correcto | Aprobado |
| Lista vacía, con 1 o 2 entidades, y con 3 o más | Misma función | Una prueba por caso | Correcto | Aprobado |
| Descripciones nulas o vacías | `longitud_descripcion()` | 3 pruebas | Miden 0 | Aprobado |
| No modifica la lista original | `sorted()` | `test_no_modifica_la_lista_original` | Correcto | Aprobado |
| Empates en orden original | `sorted()` estable | `test_empates_mantienen_el_orden_original` | Correcto | Aprobado |
| Comentarios, docstrings y complejidad | Docstring | doctest y revisión | O(n log n) en tiempo y O(n) en espacio | Aprobado |
| Casos de prueba por escenario | `python/tests/test_top_descripciones.py` | unittest | 12 aprobadas | Aprobado |

## Requisitos transversales

| Requisito | Archivo | Validación | Resultado real | Estado |
|-----------|---------|------------|----------------|--------|
| Estructura de carpetas separada por secciones | Raíz del repositorio | Revisión | Correcto | Aprobado |
| Datos ficticios coherentes entre seeder, CSV y JSON | `EntidadSeeder.php`, `activos_validos.csv`, `activos.json` | Una prueba en Laravel y otra en Python | Idénticos | Aprobado |
| Docker Compose | `docker-compose.yml`, `backend/Dockerfile` | Arranque desde un clon limpio | Correcto | Aprobado |
| Instrucciones manuales para Windows, macOS y Linux | `README.md` | Revisión | Documentadas | No ejecutado (Laravel sin Docker no se probó en ningún sistema) |
| Datos de ejemplo solo en bases nuevas; los cambios de la API persisten entre arranques | `backend/docker-entrypoint.sh` | Bases temporales: edición y eliminación, `restart`, contenedor recreado y arranque limpio | Cambios conservados; la base nueva recibe 15 activos | Aprobado |
| Archivos de bloqueo | `composer.lock`, `package-lock.json` | `composer install` y `npm ci` | Correcto | Aprobado |
| Procedimiento documentado comprobado | `README.md` | Clon limpio con Docker | Correcto | Aprobado |
| Comentarios en español en el código propio | Todo el código propio | Revisión de la auditoría | Correcto | Aprobado |
| Documentación obligatoria | `README.md` y `docs/` | Revisión | Completa | Aprobado |
| Registro de uso de IA | `docs/USO_DE_IA.md` | Revisión | Completo | Aprobado (modelo confirmado por el usuario: Claude Opus 5.5, esfuerzo Medio) |
| Git con commits por etapas, sin secretos | `.gitignore`, historial | `git log` y búsqueda de secretos | 8 commits; sin secretos ni datos personales en los archivos | Aprobado |
| Sin autenticación ni servicios externos | Backend y frontend | Revisión (se retiró Sanctum) | Correcto | Aprobado |
