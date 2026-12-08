# Proyecto: Evaluación de Codificación para Desarrollador Web Jr

## Condiciones de trabajo con Claude Code

Usa exclusivamente Claude Code con mi suscripción personal Claude Pro. Trabaja en `~/IT-Asset-Manager`, en modo local con permisos manuales. Confirma la ruta y revisa Git y las instrucciones aplicables antes de editar. Mantén ActivosIT fuera del alcance. Usa datos sintéticos y mantén secretos e información interna fuera de servicios externos. Solicita autorización antes de publicar, hacer push, desplegar, ampliar accesos, cambiar configuraciones globales o instalar software de sistema, Skills y plugins de terceros. Las dependencias del proyecto pueden instalarse dentro de su entorno local una vez autorizada la implementación.

Usa el diagnóstico ya realizado en esta sesión. Tu primera respuesta a este prompt debe presentar un plan para las cinco secciones, criterios de aceptación y decisiones que afecten la entrega. Evalúa si Docker Compose puede proporcionar PHP y Composer sin instalarlos en macOS. Señala cualquier requisito o rúbrica oficial pendiente y pide una sola autorización para comenzar. Una vez autorizada la implementación, resuelve las decisiones técnicas menores durante el trabajo por fases.

Antes de cada fase, identifica y consulta solo las Skills pertinentes que reconozca la sesión. Comprueba según corresponda `project-architect`, `backend-engineer`, `database-engineer`, `ui-ux-designer`, `qa-engineer`, `security-auditor` y `technical-writer`. Si una no está disponible, indícalo y continúa con Claude Code. Revisa el contenido de cualquier script de una Skill antes de ejecutarlo. Los requisitos de la evaluación prevalecen sobre las recomendaciones de las Skills.

Mantén `CLAUDE.md` con instrucciones permanentes y `docs/PROGRESO.md` con decisiones, avances, pruebas y pendientes. Prioriza los requisitos obligatorios. Para React, usa la previsualización local de Claude Desktop o el navegador disponible. Comprueba los filtros, los estados, la consola y las resoluciones indicadas más abajo. Si puedes obtener capturas, usa solo capturas reales.

En `docs/USO_DE_IA.md`, además del registro detallado de la sección 9, indica las Skills consultadas, los plugins y servidores MCP empleados, su propósito y sus limitaciones. Registra la participación humana que realmente ocurrió. ChatGPT GPT-6.2 ayudó a preparar el prompt y la estructura inicial. Claude Code será la única IA que implemente, modifique y audite el código.

Actúa como un desarrollador full-stack senior, arquitecto de software, especialista en QA y mentor de desarrollo web.

Necesito desarrollar un proyecto completo para una evaluación técnica de Desarrollador Web Junior. La empresa permite expresamente el uso de inteligencia artificial y solicita documentar al final los prompts, modelos y herramientas utilizados.

El plazo máximo de entrega es de 48 horas.

## 1. Objetivo general

Desarrollar un proyecto llamado **IT Asset Manager**, orientado a la gestión de activos tecnológicos, que cumpla íntegramente los requisitos de la evaluación técnica.

El proyecto debe ser funcional, profesional, fácil de instalar, fácil de evaluar y suficientemente sencillo para que un desarrollador junior pueda comprenderlo, explicarlo y mantenerlo.

Evita la sobreingeniería, las abstracciones innecesarias y las funcionalidades que no aporten valor a los requisitos solicitados.

Todo el código propio debe estar documentado con comentarios claros en español que expliquen su lógica y funcionamiento.

## 2. Instrucciones de trabajo

Antes de comenzar:

- Inspecciona el directorio de trabajo.
- Verifica las herramientas y versiones instaladas.
- Comprueba la disponibilidad de PHP, Composer, Python, Node.js, npm, Git y Docker.
- Selecciona versiones estables y compatibles.
- Crea un plan de implementación.
- Identifica posibles riesgos o incompatibilidades.
- Crea una carpeta independiente para este proyecto, sin modificar otros proyectos existentes.
- No elimines archivos ajenos ni modifiques configuraciones globales sin autorización.

Después de que autorice el plan, procede con la implementación y resuelve las decisiones técnicas menores durante el trabajo.

No te limites a proporcionar ejemplos de código en la terminal: crea los archivos reales, instala las dependencias necesarias, ejecuta las pruebas y corrige los errores encontrados.

## 3. Requisitos obligatorios de la evaluación

### Sección 1. Back-End con PHP y Laravel

Desarrolla una API RESTful para gestionar activos tecnológicos.

La entidad deberá contener exactamente los siguientes atributos obligatorios:

- id: entero, autoincremental, clave primaria.
- nombre: cadena de texto.
- descripcion: texto.
- estado: enum con los valores activo e inactivo.
- fecha_creacion: timestamp.

Implementa los siguientes endpoints:

- GET /entidades
- GET /entidades/{id}
- POST /entidades
- PUT /entidades/{id}
- DELETE /entidades/{id}

Respeta las rutas solicitadas. Si Laravel utiliza un prefijo /api, configura también las rutas requeridas sin dicho prefijo y documenta las rutas disponibles.

Implementa:

- Modelo Eloquent.
- Migraciones.
- Controlador RESTful.
- Validaciones mediante Form Requests o mecanismos equivalentes de Laravel.
- Seeders con datos de ejemplo.
- Manejo de excepciones.
- Respuestas JSON consistentes.
- Códigos HTTP adecuados.
- Pruebas automatizadas de los endpoints.

Considera los siguientes códigos HTTP:

- 200: consulta o actualización exitosa.
- 201: creación exitosa.
- 204: eliminación exitosa.
- 404: entidad no encontrada.
- 422: datos inválidos.
- 500: error interno inesperado.

Valida el nombre, la descripción y el estado.

Permite descripciones nulas o vacías para que exista coherencia con el requisito de detectar entidades con descripciones faltantes. Documenta esta decisión como supuesto de implementación.

La fecha de creación debe generarse automáticamente y conservarse durante las actualizaciones.

Utiliza SQLite como base de datos predeterminada para facilitar la instalación y evaluación.

Evita exponer información sensible en las respuestas de error.

### Sección 2. Back-End con Python

Desarrolla un script en Python que reciba la ruta de un archivo CSV y genere un informe JSON.

El archivo CSV deberá contener las columnas correspondientes a la entidad definida.

El informe debe incluir:

- Número total de entidades.
- Número de entidades activas.
- Número de entidades inactivas.
- Número de entidades con descripciones faltantes.
- Lista de entidades con descripciones faltantes.

Implementa:

- Validación de existencia del archivo.
- Validación de la ruta.
- Validación de encabezados y estructura.
- Validación de los estados permitidos.
- Manejo de archivos vacíos.
- Manejo de errores de lectura.
- Compatibilidad con UTF-8 y UTF-8 BOM.
- Detección de descripciones nulas, vacías o compuestas únicamente por espacios.
- Argumentos de línea de comandos mediante argparse.
- Generación del informe JSON en un archivo de salida.
- Pruebas automatizadas utilizando unittest.

Utiliza preferentemente la biblioteca estándar de Python para evitar dependencias innecesarias.

Incluye archivos CSV de ejemplo, tanto válidos como inválidos.

Documenta el comportamiento ante registros incorrectos y evita omitirlos silenciosamente.

### Sección 3. Front-End con React

Desarrolla una aplicación React utilizando JavaScript y Vite.

Crea un componente que muestre una lista de activos tecnológicos.

Requisitos obligatorios:

- Obtener los datos mediante fetch desde un archivo JSON estático que simule un endpoint API.
- Utilizar useState.
- Utilizar useEffect.
- Permitir filtrar por estado activo e inactivo.
- Incluir una opción para mostrar todos los activos.
- Aplicar CSS responsive.

Implementa adicionalmente:

- Indicador de carga.
- Manejo de errores.
- Mensaje cuando no existan resultados.
- Contadores de entidades.
- Componentes reutilizables cuando aporten claridad.
- Etiquetas visuales para distinguir los estados.
- Accesibilidad básica.
- Pruebas del filtrado y renderizado.

El modo predeterminado debe utilizar el archivo JSON estático, tal como solicita la evaluación.

Si resulta sencillo, agrega un modo opcional para consultar la API real de Laravel mediante una variable de entorno, sin sustituir ni afectar el funcionamiento del modo simulado.

No utilices TypeScript, Tailwind ni bibliotecas de componentes visuales. El objetivo es demostrar conocimientos de JavaScript, React y CSS.

### Sección 4. Panel de control con CSS

Crea un dashboard integrado en la aplicación React que incluya:

- Encabezado.
- Barra lateral de navegación.
- Área principal de contenido.
- Tarjetas de indicadores.
- Listado de activos.
- Filtros por estado.

Utiliza CSS Grid o Flexbox.

Implementa:

- Diseño adaptable a computadoras, tablets y celulares.
- Media queries.
- Estados hover.
- Estados active.
- Estado visual del elemento de navegación seleccionado.
- Estados focus-visible para navegación por teclado.
- Colores con contraste adecuado.
- Prevención de desbordamientos horizontales.

El diseño debe ser moderno, limpio y profesional, orientado a un sistema empresarial de gestión de activos tecnológicos.

Evita animaciones excesivas y elementos decorativos innecesarios.

### Sección 5. Desafío lógico y algorítmico

Desarrolla una función en Python que reciba una lista de entidades y devuelva las tres entidades con las descripciones más largas, ordenadas de mayor a menor.

La función debe:

- Manejar listas vacías.
- Manejar listas con una o dos entidades.
- Manejar listas con tres o más entidades.
- Manejar descripciones nulas o vacías.
- No modificar la lista original.
- Mantener el orden original cuando dos descripciones tengan la misma longitud.
- Incluir comentarios y docstrings.
- Documentar su complejidad temporal y espacial.

Incluye casos de prueba para cada escenario.

Utiliza una solución clara que un desarrollador junior pueda explicar.

## 4. Organización del repositorio

Utiliza una estructura similar a la siguiente, adaptándola únicamente cuando sea necesario:

    it-asset-manager/
        backend/
        frontend/
        python/
            reportes/
            algoritmos/
            tests/
            ejemplos/
        docs/
        docker-compose.yml
        .gitignore
        .env.example
        README.md

Mantén una separación clara entre las cinco secciones de la evaluación.

Utiliza nombres descriptivos para archivos, funciones, clases y variables.

No incluyas archivos generados innecesarios, credenciales, dependencias instaladas ni datos personales en Git.

## 5. Datos de prueba

Genera datos ficticios relacionados con activos tecnológicos:

- Computadoras de escritorio.
- Laptops.
- Monitores.
- Impresoras.
- Servidores.
- Equipos de red.
- Dispositivos de almacenamiento.

Incluye activos e inactivos, descripciones de diferentes longitudes y registros con descripciones faltantes.

Mantén coherencia entre los datos del seeder de Laravel, el CSV y el JSON estático utilizado por React.

No utilices datos reales de empresas ni inventarios existentes.

## 6. Instalación y ejecución

Prepara el proyecto para que pueda ejecutarse mediante Docker Compose.

También proporciona instrucciones de instalación manual para Windows, macOS y Linux, cuando sean aplicables.

Documenta:

- Requisitos previos.
- Versiones utilizadas.
- Instalación de dependencias.
- Configuración de variables de entorno.
- Creación de la base de datos.
- Migraciones.
- Carga de datos de ejemplo.
- Inicio del Back-End.
- Inicio del Front-End.
- Ejecución del script Python.
- Ejecución de todas las pruebas.
- Puertos y URLs.
- Solución de problemas comunes.

Utiliza archivos de bloqueo de dependencias cuando corresponda.

Comprueba que el procedimiento documentado funcione realmente.

## 7. Pruebas y control de calidad

Ejecuta pruebas reales para cada sección.

Para Laravel, verifica:

- Consulta de todas las entidades.
- Consulta por ID.
- Creación válida.
- Creación inválida.
- Actualización válida.
- Actualización inválida.
- Eliminación.
- Consulta de un ID inexistente.
- Persistencia de fecha_creacion.

Para Python, verifica:

- CSV válido.
- Archivo inexistente.
- CSV sin registros.
- Encabezados incorrectos.
- Estados inválidos.
- Descripciones faltantes.
- Generación correcta del JSON.
- Casos límite del algoritmo.

Para React, verifica:

- Carga del JSON.
- Renderizado de entidades.
- Filtro activo.
- Filtro inactivo.
- Filtro todos.
- Ausencia de resultados.
- Manejo de errores.
- Compilación de producción.

Para CSS, verifica el diseño en resoluciones representativas de 375, 768, 1024 y 1440 píxeles.

Si dispones de herramientas de automatización de navegador, utilízalas para validar el funcionamiento visual y obtener capturas reales.

No declares una prueba como aprobada si no fue ejecutada.

Registra los comandos utilizados, sus resultados y cualquier prueba pendiente.

## 8. Documentación obligatoria

Genera los siguientes archivos:

### README.md

Debe incluir:

- Descripción del proyecto.
- Objetivo.
- Tecnologías utilizadas.
- Arquitectura.
- Estructura de carpetas.
- Instrucciones de instalación.
- Ejecución de cada sección.
- Tabla de endpoints.
- Ejemplos de peticiones y respuestas.
- Ejemplo del informe JSON.
- Instrucciones de pruebas.
- Supuestos realizados.
- Limitaciones conocidas.
- Evidencias de funcionamiento, si están disponibles.
- Referencias a la documentación adicional.

### docs/EVALUACION.md

Crea una matriz de cumplimiento que relacione cada requisito original con:

- Sección de la evaluación.
- Archivo donde se implementó.
- Método de validación.
- Resultado real.
- Estado: aprobado, pendiente o no ejecutado.

### docs/PRUEBAS.md

Incluye:

- Casos de prueba.
- Comandos ejecutados.
- Resultados reales.
- Errores encontrados.
- Correcciones realizadas.
- Pruebas pendientes.

### docs/GUIA_DEFENSA_TECNICA.md

Prepara una guía de estudio para que pueda explicar personalmente el proyecto durante una entrevista.

Incluye explicaciones sencillas sobre:

- Qué es una API REST.
- Qué es CRUD.
- Arquitectura MVC.
- Modelos, controladores y rutas.
- Migraciones y Eloquent.
- Validaciones y códigos HTTP.
- Procesamiento de archivos CSV.
- Diccionarios y listas en Python.
- Funciones y algoritmos de ordenamiento.
- Componentes de React.
- useState y useEffect.
- Fetch y asincronía.
- Filtrado de arreglos.
- CSS Grid y Flexbox.
- Diseño responsive.
- Git y Docker.
- Preguntas probables de entrevista con respuestas explicadas.
- Ejercicios para comprobar que comprendo el código.

## 9. Registro del uso de inteligencia artificial

Este apartado es obligatorio por solicitud expresa de la empresa.

Crea el archivo docs/USO_DE_IA.md.

Registra de manera transparente:

- Todos los prompts relevantes utilizados, incluyendo este prompt maestro completo.
- Fecha de utilización.
- Plataforma de inteligencia artificial.
- Nombre del modelo realmente utilizado, cuando pueda verificarse.
- Herramientas empleadas.
- Objetivo de cada prompt.
- Archivos o secciones afectados.
- Resultados obtenidos.
- Correcciones realizadas.
- Validaciones efectuadas.
- Participación humana efectivamente realizada.

Registra inicialmente que ChatGPT, modelo GPT-6.2, fue utilizado para preparar el prompt maestro y proponer la estructura inicial del proyecto.

Registra el modelo de Claude que realmente esté activo en la sesión. Si no puedes verificar su nombre exacto, indícalo como no verificado y solicita al usuario confirmarlo.

No inventes modelos, prompts, herramientas, resultados, revisiones humanas ni fechas.

Agrega al final del README una sección titulada **Prompts, modelos y herramientas de inteligencia artificial utilizados**, con un resumen y un enlace al registro completo.

Mantén actualizado este registro durante todo el desarrollo.

## 10. Control de versiones

Inicializa un repositorio Git local independiente.

Realiza commits descriptivos por etapas:

- Configuración inicial.
- API REST Laravel.
- Procesamiento CSV con Python.
- Interfaz React.
- Diseño responsive.
- Desafío algorítmico.
- Pruebas y correcciones.
- Documentación final.

No inventes un historial de desarrollo ni alteres las fechas de los commits.

No publiques el repositorio en GitHub ni lo hagas público sin mi autorización.

Verifica que no existan credenciales, tokens, claves privadas o archivos sensibles antes de preparar la publicación.

## 11. Auditoría final

Antes de considerar terminado el proyecto:

- Revisa nuevamente los requisitos originales.
- Comprueba que estén cubiertas las cinco secciones.
- Revisa la estructura y calidad del código.
- Comprueba los comentarios del código propio.
- Busca errores y vulnerabilidades básicas.
- Ejecuta nuevamente las pruebas.
- Comprueba la compilación del Front-End.
- Verifica la instalación documentada.
- Revisa el registro de inteligencia artificial.
- Identifica funcionalidades incompletas.
- Elimina archivos temporales innecesarios.
- Comprueba el estado del repositorio Git.

No agregues autenticación, roles, servicios externos ni funcionalidades complejas que no hayan sido solicitadas.

## 12. Entrega final

Al terminar, presenta un informe con:

1. Ruta del proyecto.
2. Estructura final.
3. Tecnologías y versiones reales utilizadas.
4. Cumplimiento de cada sección.
5. Pruebas ejecutadas y resultados.
6. Errores corregidos.
7. Limitaciones y pendientes.
8. Instrucciones exactas para iniciar el proyecto.
9. URLs para visualizar el sistema.
10. Estado de Git.
11. Ubicación del registro de prompts, modelos y herramientas.
12. Recomendaciones para preparar mi defensa técnica.

Prioriza el cumplimiento de los requisitos, la funcionalidad, la claridad del código y la facilidad de evaluación por encima de las funcionalidades adicionales.

Comienza con el plan y espera mi autorización para implementar.
