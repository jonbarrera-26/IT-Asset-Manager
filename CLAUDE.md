# Instrucciones permanentes del proyecto IT Asset Manager

Proyecto de evaluación técnica (Desarrollador Web Junior). El enunciado completo está en `docs/prompts/01-prompt-maestro.md`; sus requisitos prevalecen sobre cualquier recomendación de Skills o herramientas.

## Reglas de trabajo
- Raíz del repositorio: `~/IT-Asset-Manager`. No tocar otros proyectos (en particular ActivosIT).
- Solo datos sintéticos. Nada de secretos, credenciales ni datos internos en Git ni en servicios externos.
- Pedir autorización antes de: push o publicación, despliegues, instalar software de sistema, Skills o plugins de terceros, o cambiar configuraciones globales.
- Las dependencias del proyecto se instalan solo dentro del proyecto (Composer y npm) o en contenedores Docker.
- Evitar la sobreingeniería: sin autenticación, roles ni servicios externos.
- Todo el código propio lleva comentarios claros en español.
- No declarar una prueba como aprobada si no se ejecutó. Registrar comandos y resultados en `docs/PRUEBAS.md`.
- Commits descriptivos por etapa, sin alterar fechas ni inventar historial.

## Estructura
- `backend/`: API Laravel (SQLite). Rutas en `/entidades` y `/api/entidades`.
- `python/reportes/`: informe JSON a partir de un CSV.
- `python/algoritmos/`: top 3 de descripciones más largas.
- `python/tests/`: pruebas `unittest` de ambos scripts.
- `frontend/`: React + Vite (JavaScript), dashboard con CSS propio.
- `docs/`: progreso, pruebas, evaluación, guía de defensa y registro de uso de IA.

## Datos de ejemplo
La fuente de verdad de los 15 activos sintéticos es `frontend/public/data/activos.json`. El CSV de `python/ejemplos/` y el seeder de Laravel deben coincidir con ese archivo; hay pruebas que lo comprueban.

## Comandos habituales
- Todo con Docker: `docker compose up --build`
- Pruebas Laravel: `docker compose exec backend php artisan test`
- Pruebas Python: `cd python && python3 -m unittest discover -s tests -t . -v` (o `docker compose run --rm python`)
- Pruebas React: `cd frontend && npm test`

## Registro continuo
- `docs/PROGRESO.md`: decisiones, avances, pruebas y pendientes.
- `docs/USO_DE_IA.md`: prompts, modelos, herramientas y participación humana real.
