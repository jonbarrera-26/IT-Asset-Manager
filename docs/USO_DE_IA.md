# Uso de inteligencia artificial

La empresa permite el uso de IA y pide documentar los prompts, modelos y herramientas. Este registro se mantuvo durante todo el desarrollo y solo incluye lo que ocurrió realmente.

## Resumen

| Plataforma | Modelo | Uso | Verificación del modelo |
|------------|--------|-----|-------------------------|
| ChatGPT | GPT-6.2 | Preparar el prompt maestro y proponer la estructura inicial del proyecto. No escribió código del repositorio. | Declarado por el usuario. |
| Claude Code (app de escritorio Claude, pestaña Code; suscripción Claude Pro) | Claude Opus 5.5 (`claude-opus-5-5`) | Diagnóstico, plan, implementación, pruebas, auditoría y documentación. **Fue la única IA que implementó y modificó el código.** | Confirmado por el usuario: la app mostraba Claude Opus 5.5 con esfuerzo **Medio** durante la revisión. Coincide con el identificador que reporta el entorno de Claude Code. |

| Codex | No especificado | Supervisar las aprobaciones de las acciones de Claude Code, probar los filtros del dashboard en Claude Desktop y hacer una revisión de entrega de **solo lectura**, con ejecución de las pruebas de Python y React. No modificó archivos del repositorio. | Declarado por el usuario. |

Fecha de todo el trabajo con Claude Code: **2026-12-05**.

## Herramientas, Skills, plugins y servidores MCP

| Herramienta | Propósito | Limitaciones observadas |
|-------------|-----------|-------------------------|
| Claude Code: lectura, escritura y edición de archivos; terminal (Bash) | Crear los archivos, ejecutar comandos, pruebas, Docker y Git. | Funciona con permisos manuales: cada acción se aprobó o rechazó bajo la supervisión de Codex. Un rechazo cambió el plan de pruebas (ver P3). |
| Skills locales (`~/.claude/skills`): project-architect, backend-engineer, database-engineer, ui-ux-designer, qa-engineer, security-auditor, technical-writer | Listas de comprobación consultadas antes de cada fase. | Cada una tiene dos líneas de procedimiento genérico y ningún script; no aportan conocimiento específico de Laravel, React ni Python. Las Skills devops-engineer, production-readiness y project-handoff no se usaron porque no se pide despliegue. |
| Skill integrada `anthropic-skills:built-in-browser` | Instrucciones de uso del navegador integrado. | Solo es documentación de la herramienta. |
| Servidor MCP `Claude_Browser` (navegador integrado de Claude Desktop) | Previsualizar React, medir el desbordamiento con JavaScript, probar el teclado, el hover y los filtros, leer la consola y la red, y obtener las capturas reales de `docs/capturas/`. | Las capturas son JPEG de baja resolución. El tamaño de ventana se emula, y a 1440 px la imagen se reduce para caber en el panel. |
| Docker Desktop 29.7.2 y Docker Compose v5.4.0 (imágenes oficiales `composer:2`, `php:8.5-cli`, `node:24-alpine` y `python:3.12-slim`) | Proporcionar PHP, Composer, Node y Python sin instalarlos en macOS. | Docker Desktop se inició fuera de Claude Code; Claude Code no puede arrancarlo. |
| npm (registro público) y Packagist | Instalar las dependencias del proyecto. | `npm ci` avisa de que no se ejecuta el script de instalación de `fsevents` (opcional en macOS); no afecta. |

**Plugins:** la cuenta de claude.ai no tiene ninguno activado. En local están `cc-plugin-agents-md`, que carga las instrucciones globales del usuario, y `easel`, de gráficos, que no se usó. No se instaló ningún plugin ni Skill de terceros. Claude in Chrome y el control del ordenador estaban disponibles, pero no se usaron.

**Datos y privacidad:** solo se usaron datos sintéticos. No se envió información del usuario a servicios externos, salvo las descargas de dependencias e imágenes Docker. El proyecto ActivosIT no se abrió ni se modificó.

## Registro de prompts

### P0. Diagnóstico inicial
- **Fecha:** 2026-12-05
- **Plataforma / modelo:** Claude Code / Claude Opus 5.5
- **Prompt (resumen fiel):** preparar el diagnóstico de la evaluación trabajando solo con Claude Code en `~/IT-Asset-Manager`; confirmar la ruta y Git; identificar las Skills, los plugins y las herramientas; pedir el enunciado y la rúbrica; fase de solo lectura; no abrir ActivosIT; usar datos sintéticos.
- **Objetivo:** conocer el entorno antes de planificar.
- **Resultado:** carpeta vacía y sin Git; Node 24.19, npm 11.17, Python 3.9.6, SQLite 3.54, Docker 29.7 y Git 2.54 disponibles; PHP y Composer no instalados; 10 Skills locales; ningún plugin de claude.ai activado.
- **Archivos afectados:** ninguno.

### P1. Prompt maestro y plan
- **Fecha:** 2026-12-05
- **Plataforma / modelo:** el prompt se preparó con ChatGPT (GPT-6.2) y se entregó a Claude Code (Claude Opus 5.5) como archivo local.
- **Prompt:** texto completo en [`docs/prompts/01-prompt-maestro.md`](prompts/01-prompt-maestro.md).
- **Objetivo:** obtener un plan para las cinco secciones, criterios de aceptación y una evaluación de PHP y Composer mediante Docker Compose.
- **Resultado:** plan por fases con criterios de aceptación y decisiones D1 a D8 (`docs/PROGRESO.md`). Se detectó que Docker Desktop no estaba en ejecución.
- **Archivos afectados:** ninguno (solo lectura).

### P2. Autorización
- **Fecha:** 2026-12-05
- **Prompt:** «Sí, autorizo».
- **Objetivo:** autorizar la implementación, `git init`, la descarga de imágenes Docker y la instalación de dependencias dentro del proyecto.
- **Resultado:** implementación de la fase 0 y de la sección 1 (API Laravel, 20 pruebas aprobadas).
- **Archivos afectados:** estructura inicial, `backend/`, `docker-compose.yml` y `docs/`.

### P3. Corrección de seguridad durante la prueba manual de la API
- **Fecha:** 2026-12-05
- **Contexto:** durante la supervisión de aprobaciones (Codex) se rechazó un comando que iba a borrar `backend/database/database.sqlite` y a publicar los puertos en todas las interfaces.
- **Prompt:** «Para continuar con la prueba local, configura ambos puertos publicados de Docker Compose para escuchar solo en 127.0.0.1. Conserva el archivo database.sqlite actual y usa una base SQLite de prueba separada y descartable. Después vuelve a ejecutar las pruebas de la API y continúa con el plan aprobado.»
- **Resultado:** puertos en `127.0.0.1`; `DB_DATABASE` configurable para usar una base descartable; prueba manual con curl sobre `/tmp/prueba_api.sqlite` dentro del contenedor; se corrigieron los errores E2 y E3 (`docs/PRUEBAS.md`). Después se implementaron las secciones 2 a 5, la auditoría y la documentación.
- **Archivos afectados:** `docker-compose.yml`, `backend/docker-entrypoint.sh`, `.env.example` y todas las secciones posteriores.

### P4. Decisiones y confirmaciones tras la entrega inicial
- **Fecha:** 2026-12-05
- **Prompts (resumen fiel):** «Déjala como está», sobre `database.sqlite` tras el incidente E10; confirmación del modelo mostrado en la app (Claude Opus 5.5, esfuerzo Medio); usar el prompt maestro como referencia mientras no se confirme la rúbrica oficial y mantener el repositorio solo en local hasta autorizar su publicación.
- **Resultado:** decisiones registradas en la documentación (commits `3c3480d` y `a316ab4`). No hubo cambios de código.

### P5. Correcciones antes de cerrar la entrega
- **Fecha:** 2026-12-05
- **Prompt (resumen fiel):** que el arranque con Docker cargue los 15 activos solo en una base nueva y conserve en los arranques posteriores las ediciones y eliminaciones hechas por la API; verificarlo con bases SQLite temporales sin tocar `database.sqlite`; corregir la atribución de este registro; retirar el pendiente de la hora de inicio del plazo; repetir las pruebas y dejar un commit local, sin publicar.
- **Resultado:** `backend/docker-entrypoint.sh` ejecuta el seeder solo si la tabla `entidades` no existía antes de migrar. Verificado: un cambio y una eliminación persisten tras `restart` y tras recrear el contenedor, y una base limpia recibe los 15 activos (`docs/PRUEBAS.md`, E11). Atribución corregida en este documento y en el README.
- **Archivos afectados:** `backend/docker-entrypoint.sh`, `backend/database/seeders/EntidadSeeder.php`, `README.md` y `docs/`.

## Correcciones y validaciones

Los errores encontrados y sus correcciones (E1 a E11) están en [`docs/PRUEBAS.md`](PRUEBAS.md). Destacan:

- **E1:** el comando de Laravel `install:api` añadió Sanctum (autenticación), que se retiró por no pedirse.
- **E11:** el arranque con Docker ejecutaba el seeder en cada inicio y revertía las ediciones y eliminaciones de los activos 1 a 15. Ahora solo siembra una base nueva.
- **E10 (incidente):** al ejecutar las pruebas de Laravel con `DB_DATABASE` definido en Compose, PHPUnit usó `database.sqlite` en lugar de SQLite en memoria y la modificó (añadió la tabla `entidades`, vacía). Esto contradijo la indicación de P3. Se detectó por un checksum guardado de antemano, se corrigió `phpunit.xml` y se verificó con una base señuelo. El usuario decidió dejar el archivo como está.

Todas las validaciones (pruebas automatizadas, curl, navegador e instalación desde un clon limpio) están registradas con sus resultados reales en `docs/PRUEBAS.md` y `docs/EVALUACION.md`.

## Participación humana y supervisión efectivamente realizadas

**Usuario:**

- Redacción, con ayuda de ChatGPT, del prompt maestro y de las condiciones de trabajo.
- Autorización explícita del plan de implementación (P2).
- Decisión de conservar `backend/database/database.sqlite` tras el incidente E10 (P4).
- Confirmación del modelo mostrado en la app, de la referencia al prompt maestro y de mantener el repositorio en local (P4).
- Encargo de las correcciones finales (P5).

**Codex (supervisión, sin modificar el repositorio):**

- Supervisión de las aprobaciones y rechazos de las acciones de Claude Code, incluido el rechazo y la indicación de seguridad de P3.
- Prueba de los filtros del dashboard en Claude Desktop.
- Revisión de entrega de solo lectura, con ejecución de las pruebas de Python y React.

**Claude Code:** implementó y modificó todo el código y la documentación del repositorio.

No consta ninguna edición directa de archivos del repositorio por personas ni por otras IA.

## Pendiente de confirmar

- La rúbrica oficial de la empresa, si es distinta del prompt maestro (mientras tanto, el prompt maestro es la referencia).
