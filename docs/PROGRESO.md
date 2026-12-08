# Progreso del proyecto

## Decisiones

| # | Decisión | Motivo |
|---|----------|--------|
| D1 | La raíz del repositorio es `~/IT-Asset-Manager`, sin subcarpeta `it-asset-manager/`. | La carpeta ya estaba creada para este proyecto y estaba vacía. |
| D2 | PHP y Composer se usan mediante Docker (imágenes oficiales `php` y `composer`), sin instalarlos en macOS. | No estaban instalados y el enunciado pide Docker Compose. |
| D3 | `descripcion` admite nulo o vacío. | Requisito explícito: detectar entidades con descripciones faltantes. |
| D4 | Las rutas de la API existen en `/entidades` y en `/api/entidades`. | Respetar las rutas pedidas sin perder la convención de Laravel. |
| D5 | El script CSV informa todos los registros inválidos con su número de línea y termina con error, sin generar un informe parcial. | Evitar omitir registros en silencio y que el informe sea ambiguo. |
| D6 | El estado del CSV solo admite `activo` o `inactivo` (se ignoran espacios alrededor; mayúsculas no válidas). | Coherencia con el enum de la API. |
| D7 | En el algoritmo, una descripción nula o solo con espacios mide 0. | Coherencia con la detección de descripciones faltantes del CSV. |
| D8 | `frontend/public/data/activos.json` es la fuente de verdad de los datos sintéticos. | Mantener coherencia entre seeder, CSV y JSON. |
| D9 | Puertos de Docker publicados solo en 127.0.0.1. | Indicación recibida en la supervisión de aprobaciones (Codex, P3): la API y React no deben ser accesibles desde la red local. |
| D10 | Las pruebas manuales usan una base SQLite descartable (`DB_DATABASE`) y nunca `database.sqlite`. | Indicación recibida en la supervisión de aprobaciones (Codex, P3): conservar la base actual. |
| D11 | Se eliminaron `backend/CLAUDE.md` y `backend/AGENTS.md` de la plantilla de Laravel. | Indicaban a los agentes instalar PHP en el sistema, en contra de las reglas del proyecto. |
| D12 | Sin Sanctum ni autenticación. | No se pide; `install:api` lo había añadido. |
| D13 | PHPUnit fija la base en memoria con `<server force="true">` y `<env force="true">`. | Incidente E10: Docker deja `DB_DATABASE` en `$_SERVER` y las pruebas modificaron `database.sqlite`. |
| D14 | La navegación del panel usa enlaces internos (`#resumen`, `#inventario`), sin enrutador. | Evitar dependencias y complejidad innecesarias. |
| D15 | Un CSV solo con encabezados genera un informe en 0 con aviso; un archivo vacío es un error. | Distinguir «sin registros» de «archivo inválido». |
| D16 | No se aprueba el script de instalación de `fsevents` (npm). | Es opcional en macOS y el proyecto funciona sin él. |
| D17 | `backend/database/database.sqlite` se deja como quedó tras el incidente E10 (tabla `entidades` vacía añadida). | Decisión del usuario. |
| D18 | El modelo de Claude queda confirmado por el usuario: Claude Opus 5.5, esfuerzo Medio. | Confirmación en la app. |
| D19 | En Docker, el seeder solo se ejecuta si la tabla `entidades` no existía antes de migrar. | Conservar en cada arranque las ediciones y eliminaciones hechas con la API (E11). |

## Avance por fases

- [x] Fase 0. Configuración inicial: Git, estructura, datos sintéticos, CLAUDE.md.
- [x] Sección 1. API Laravel 13.45 sobre PHP 8.5 (Docker). 20 pruebas aprobadas y prueba manual con base descartable.
- [x] Sección 2. Informe CSV con Python (solo biblioteca estándar, compatible con 3.9 y 3.12). 22 pruebas.
- [x] Sección 3. Lista React (React 19.3, Vite 8.4): fetch del JSON estático, useState/useEffect, filtros, carga, error, vacío y contadores.
- [x] Sección 4. Dashboard con Grid y Flexbox; verificado a 375, 768, 1024 y 1440 px con capturas reales.
- [x] Sección 5. Algoritmo con sorted estable, O(n log n) en tiempo y O(n) en espacio; 12 pruebas.
- [x] Pruebas, auditoría (secretos, dependencias, aislamiento de pruebas) y verificación desde un clon limpio con Docker.
- [x] Documentación final: README, EVALUACION, PRUEBAS, GUIA_DEFENSA_TECNICA y USO_DE_IA.
- [x] Correcciones finales (P5): datos de ejemplo solo en bases nuevas, verificado con bases temporales; atribución de IA y supervisión corregida.

## Pendientes

- Rúbrica oficial: pendiente de confirmación. Mientras tanto, la referencia es el prompt maestro (`docs/prompts/01-prompt-maestro.md`).
- Instalación manual de Laravel sin Docker: documentada, pero no ejecutada.
- El repositorio se mantiene solo en local: no publicar ni hacer push hasta que el usuario lo autorice. Antes de publicar, revisar que el autor y el correo de los commits sean los que el usuario quiere mostrar.
