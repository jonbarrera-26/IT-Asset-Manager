# Guía de defensa técnica

Guía de estudio para explicar el proyecto en una entrevista. Cada tema remite al archivo real del repositorio donde se aplica. Recomendación: lee la explicación, abre el archivo indicado y explícalo en voz alta con tus palabras.

---

## 1. Qué es una API REST

Una **API** permite que dos programas se comuniquen. **REST** es un estilo para diseñar APIs sobre HTTP:

- Cada **recurso** tiene una URL: `/entidades` es la colección y `/entidades/4` es un elemento.
- El **método HTTP** indica la acción: GET para leer, POST para crear, PUT para reemplazar y DELETE para borrar.
- El servidor **no guarda estado** entre peticiones: cada petición lleva todo lo necesario.
- Las respuestas usan un formato estándar (aquí, JSON) y un **código de estado** que resume el resultado.

**En el proyecto:** `backend/routes/api.php` define las 5 rutas y `EntidadController` las atiende.

## 2. Qué es CRUD

**C**reate, **R**ead, **U**pdate y **D**elete: las cuatro operaciones básicas sobre datos.

| CRUD | HTTP | Ruta | Método del controlador |
|------|------|------|------------------------|
| Create | POST | `/entidades` | `store` |
| Read | GET | `/entidades` y `/entidades/{id}` | `index` y `show` |
| Update | PUT | `/entidades/{id}` | `update` |
| Delete | DELETE | `/entidades/{id}` | `destroy` |

## 3. Arquitectura MVC

**Modelo-Vista-Controlador** separa responsabilidades:

- **Modelo** (`app/Models/Entidad.php`): representa los datos y su relación con la base de datos.
- **Vista**: lo que ve el cliente. En una API, la «vista» es el JSON; aquí lo genera `EntidadResource`.
- **Controlador** (`EntidadController.php`): recibe la petición, usa el modelo y devuelve la respuesta.

Ventaja: cada pieza se puede cambiar o probar por separado.

## 4. Modelos, controladores y rutas en Laravel

Recorrido de una petición `GET /entidades/4`:

1. **Ruta** (`routes/api.php`): `Route::get('/entidades/{id}', 'show')->whereNumber('id')` dirige la petición a `show`. `whereNumber` hace que `/entidades/abc` dé 404.
2. **Controlador**: `Entidad::findOrFail($id)` busca la entidad y, si no existe, lanza una excepción que termina en 404.
3. **Resource**: `new EntidadResource($entidad)` da forma al JSON.

**Por qué hay rutas con y sin `/api`:** Laravel pone `/api` por convención, pero la evaluación pide `/entidades`. `bootstrap/app.php` carga el mismo archivo de rutas dos veces.

## 5. Migraciones y Eloquent

- Una **migración** es código que crea o modifica tablas. Funciona como un control de versiones de la base de datos: `php artisan migrate` aplica las migraciones pendientes y `migrate:rollback` las revierte. Ver `2026_12_05_073156_create_entidades_table.php`.
- **Eloquent** es el ORM de Laravel: permite trabajar con registros como objetos (`Entidad::create([...])`, `$entidad->update([...])`) sin escribir SQL. Además usa **consultas preparadas**, que protegen contra la inyección SQL.

Detalles del modelo que conviene saber explicar:

- `$table = 'entidades'`: sin esto, Laravel buscaría una tabla «entidads».
- `CREATED_AT = 'fecha_creacion'` y `UPDATED_AT = null`: Eloquent rellena la fecha al crear y no hay columna de actualización.
- `$fillable = ['nombre', 'descripcion', 'estado']`: protege contra la **asignación masiva**, porque el cliente no puede enviar `id` ni `fecha_creacion`.

## 6. Validaciones y códigos HTTP

Las reglas están en `StoreEntidadRequest`. Laravel valida **antes** de entrar al controlador; si algo falla, lanza `ValidationException`, que `bootstrap/app.php` convierte en un 422 con los errores de cada campo.

| Código | Significado | Cuándo aparece en el proyecto |
|--------|-------------|-------------------------------|
| 200 | OK | GET y PUT correctos |
| 201 | Creado | POST correcto |
| 204 | Sin contenido | DELETE correcto (no hay cuerpo) |
| 404 | No encontrado | id inexistente o no numérico |
| 405 | Método no permitido | por ejemplo, PATCH |
| 422 | Entidad no procesable | datos inválidos |
| 500 | Error interno | cualquier fallo inesperado, con mensaje genérico |

**¿Por qué el 500 no muestra el detalle?** Porque el detalle (rutas, SQL) ayudaría a un atacante. Se guarda en el log y el cliente solo ve «Error interno del servidor.».

## 7. Procesamiento de archivos CSV (Python)

Archivo: `python/reportes/generar_informe.py`. Flujo de `main()`:

1. `argparse` lee los argumentos (`entrada` y `--salida`).
2. `validar_ruta_entrada` comprueba que la ruta no esté vacía, que exista, que sea un archivo y que termine en `.csv`.
3. `leer_entidades` abre el archivo con `encoding="utf-8-sig"`, que elimina el **BOM** si existe, y usa `csv.DictReader`, que convierte cada fila en un diccionario.
4. Valida los encabezados y luego cada fila, **acumulando todos los errores** con su número de línea.
5. Si hay errores, lanza `ErrorInforme`: se muestran todos y no se genera informe (código 1).
6. `generar_informe` cuenta y `escribir_informe` guarda el JSON con `ensure_ascii=False` para conservar las tildes.

**¿Por qué no omitir las filas malas?** Porque el informe daría totales falsos sin que nadie se enterara.

## 8. Diccionarios y listas en Python

- **Lista** (`[...]`): colección ordenada; se accede por posición (`activos[0]`).
- **Diccionario** (`{"clave": valor}`): pares clave-valor; se accede por clave (`fila["estado"]`).
- **Comprensión de listas:** `[e for e in entidades if e["estado"] == "activo"]` crea una lista filtrada en una línea.
- **Conjunto** (`set`): sin duplicados y con búsqueda muy rápida. Se usa en `ids_vistos` para detectar ids repetidos.

## 9. Funciones y algoritmos de ordenamiento

Archivo: `python/algoritmos/top_descripciones.py`.

```python
ordenadas = sorted(entidades, key=longitud_descripcion, reverse=True)
return ordenadas[:3]
```

- `sorted` devuelve una **lista nueva**, así que la original no cambia.
- `key` indica **qué** comparar: la longitud de la descripción, donde nula o solo espacios cuentan como 0.
- `reverse=True` ordena de mayor a menor.
- La ordenación de Python (**Timsort**) es **estable**: con empates, se mantiene el orden original.
- **Complejidad:** O(n log n) en tiempo y O(n) en espacio.

**Pregunta típica:** ¿se puede hacer mejor que O(n log n)? Sí: con `heapq.nlargest(3, ...)` sería O(n log 3), prácticamente O(n), pero hay que cuidar los empates. Para pocos datos, `sorted` es más claro y fácil de explicar.

## 10. Componentes de React

Un **componente** es una función que recibe datos (**props**) y devuelve JSX, que describe la interfaz. En el proyecto:

- **Componentes de presentación** (solo muestran props): `TarjetaActivo`, `EtiquetaEstado`, `TarjetaIndicador`, `ListaActivos`, `FiltroEstado`, `Encabezado`, `BarraLateral`, `EstadoCarga` y `MensajeError`.
- **Componente con estado y lógica:** `InventarioActivos`.

`key={activo.id}` en las listas ayuda a React a identificar cada elemento cuando cambia la lista.

## 11. useState y useEffect

En `InventarioActivos.jsx`:

- `useState` guarda datos que, al cambiar, **vuelven a renderizar** el componente: `activos`, `cargando`, `error`, `filtro` e `intento`.
- `useEffect` ejecuta **efectos secundarios** (aquí, la petición de datos) después de renderizar. Su arreglo de dependencias `[intento]` hace que se repita al pulsar «Reintentar».
- La **función de limpieza** (`return () => controlador.abort()`) cancela la petición si el componente se desmonta.

Los valores **derivados**, como `contadores` y `activosFiltrados`, no se guardan en el estado: se calculan en cada renderizado a partir del estado, lo que evita tener datos duplicados que se desincronicen.

## 12. Fetch y asincronía

`obtenerActivos.js`:

- `fetch` devuelve una **promesa**; `await` espera su resultado sin bloquear la página.
- Detalle importante: **`fetch` no falla con 404 o 500**. Solo falla si no hay conexión. Por eso se comprueba `respuesta.ok`.
- `respuesta.json()` también es asíncrono y puede fallar si el cuerpo no es JSON.
- El modo se elige con `VITE_API_URL`: sin la variable, se lee `/data/activos.json`; con ella, la API real.

## 13. Filtrado de arreglos

```js
activos.filter((activo) => activo.estado === filtro)
```

`filter` recorre el arreglo y devuelve uno **nuevo** con los elementos para los que la función devuelve `true`. No modifica el original. Ver `utilidades/activos.js`.

## 14. CSS Grid y Flexbox

- **Grid** es bidimensional (filas y columnas). Se usa en el panel completo (`grid-template-areas`), en las tarjetas de indicadores y en la lista de activos.
- **Flexbox** es unidimensional (una fila o una columna). Se usa dentro de los componentes: cabecera de la tarjeta, botones del filtro y navegación en el celular.

Trucos usados contra el desbordamiento:

- `minmax(0, 1fr)`: permite que la columna se encoja por debajo del ancho de su contenido.
- `repeat(auto-fill, minmax(min(100%, 280px), 1fr))`: tantas columnas de 280 px como quepan, pero nunca más anchas que la pantalla.
- `overflow-wrap: anywhere`: corta palabras muy largas.

## 15. Diseño responsive

Media queries en `dashboard.css`:

| Ancho | Diseño |
|-------|--------|
| 1024 px o más | Barra lateral de 240 px, 4 indicadores y lista de 2 o 3 columnas |
| 768 a 1023 px | Barra lateral de 200 px, indicadores 2 x 2 y lista de 1 columna |
| Menos de 768 px | Una columna; la navegación pasa a ser una fila de enlaces |

Accesibilidad visual: `:focus-visible` solo muestra el contorno con el teclado, `prefers-reduced-motion` desactiva animaciones si el sistema lo pide y los colores cumplen el contraste WCAG AA (mínimo medido: 6,21:1).

## 16. Git y Docker

- **Git:** control de versiones. Hay un commit por etapa (`git log --oneline`) y `.gitignore` deja fuera `.env`, `vendor/`, `node_modules/` y la base SQLite.
- **Docker:** empaqueta cada programa con su entorno. **Docker Compose** levanta varios contenedores con un solo comando. Aquí, PHP y Composer funcionan **sin instalarse** en el equipo.
- Los puertos se publican en `127.0.0.1`, de modo que nadie de la red local puede acceder a la API.

---

## Preguntas probables de entrevista

**1. ¿Por qué SQLite y no MySQL?**
Lo pide la evaluación para simplificar la instalación: es un único archivo y no requiere servidor. Para cambiar a MySQL bastaría con modificar `DB_CONNECTION` en `.env`, porque Eloquent abstrae la base de datos.

**2. ¿Qué pasa si envío `fecha_creacion` en un PUT?**
Se ignora: no está en las reglas de validación ni en `$fillable`. Hay una prueba que lo comprueba.

**3. ¿Por qué `descripcion` puede ser nula?**
Porque el informe Python debe detectar descripciones faltantes; si la API las prohibiera, ese requisito no tendría sentido. Es un supuesto documentado.

**4. ¿Diferencia entre PUT y PATCH?**
PUT reemplaza el recurso completo (por eso exige `nombre` y `estado`); PATCH lo modificaría parcialmente. La evaluación solo pide PUT.

**5. ¿Cómo evitas la inyección SQL?**
Eloquent usa consultas preparadas: los valores se envían aparte de la consulta y nunca se concatenan en el SQL.

**6. ¿Por qué validar en un Form Request y no en el controlador?**
Para separar responsabilidades: el controlador queda corto y legible, y las reglas son reutilizables (`UpdateEntidadRequest` hereda de `StoreEntidadRequest`).

**7. ¿Qué es CORS y por qué lo configuraste?**
Es una protección del navegador: una página de `localhost:5173` no puede leer respuestas de `localhost:8000` salvo que el servidor lo permita. Solo se permite el origen de React.

**8. ¿Por qué usas `AbortController` en el `useEffect`?**
Para cancelar la petición si el componente se desmonta. En desarrollo, `StrictMode` monta los efectos dos veces, y se ve una petición cancelada en la pestaña de red.

**9. ¿Por qué los contadores no están en `useState`?**
Porque se pueden calcular a partir de `activos`. Guardarlos aparte permitiría que quedaran desincronizados.

**10. ¿Cómo probaste el componente sin servidor?**
Con Vitest y Testing Library, sustituyendo `fetch` por una función simulada (`vi.stubGlobal`) que devuelve los datos, un error o una respuesta vacía.

**11. ¿Qué haría falta para llevar esto a producción?**
Un servidor web real (Nginx con PHP-FPM), `APP_DEBUG=false`, HTTPS, autenticación, límite de peticiones, paginación y copias de seguridad.

**12. ¿Qué parte hizo la IA y qué parte entiendes tú?**
Responde con honestidad usando `docs/USO_DE_IA.md`: el código lo generó Claude Code bajo tus instrucciones y revisión. Demuestra tu comprensión explicando cualquier archivo y resolviendo los ejercicios siguientes.

---

## Ejercicios para comprobar que comprendes el código

Hazlos en una rama aparte (`git switch -c practica`) y ejecuta las pruebas después de cada uno.

1. **API:** añade la regla `min:3` al `nombre`. ¿Qué prueba crearías? ¿Qué código HTTP esperas con `"ab"`?
2. **API:** consulta `GET /entidades/abc` y explica por qué da 404 y no 500. Pista: `whereNumber`.
3. **Python:** ejecuta el script con `python/ejemplos/invalido_estructura.csv` y explica por qué indica la «Línea 3».
4. **Python:** cambia el estado de una fila de `activos_validos.csv` a `Activo` (con mayúscula). ¿Qué ocurre y qué prueba de coherencia falla?
5. **Algoritmo:** modifica la función para devolver las **N** descripciones más largas, con `cantidad=3` por defecto, y añade una prueba con `cantidad=5`.
6. **Algoritmo:** explica con un ejemplo de papel por qué `[{"id":1,"descripcion":"abc"},{"id":2,"descripcion":"xyz"}]` devuelve `[1, 2]` y no `[2, 1]`.
7. **React:** añade un cuarto botón de filtro «Sin descripción» usando `faltaDescripcion`. ¿Qué archivos tocas?
8. **React:** quita el arreglo de dependencias `[intento]` del `useEffect` y observa en la pestaña de red qué ocurre. Explica por qué.
9. **CSS:** cambia el punto de corte de celular de 767 a 599 px y comprueba a 700 px cómo se ve la barra lateral.
10. **Docker:** levanta la API con `DB_DATABASE=/tmp/prueba.sqlite docker compose up backend`, crea una entidad con curl y explica por qué desaparece al ejecutar `docker compose down`.
