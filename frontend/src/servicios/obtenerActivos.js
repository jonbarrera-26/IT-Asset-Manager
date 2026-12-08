/**
 * Obtiene la lista de activos tecnológicos.
 *
 * Modo predeterminado (el que pide la evaluación): lee el archivo JSON estático
 * public/data/activos.json, que simula la respuesta de un endpoint de API.
 *
 * Modo opcional: si se define la variable de entorno VITE_API_URL
 * (por ejemplo http://localhost:8000), consulta la API real de Laravel en
 * GET {VITE_API_URL}/entidades. Ese endpoint envuelve la lista en la clave "data".
 */

// Variable de entorno de Vite; vacía o sin definir = modo JSON estático.
const URL_API = (import.meta.env.VITE_API_URL ?? '').trim();

/** Indica si la aplicación usa la API real en lugar del JSON estático. */
export const usaApiReal = URL_API !== '';

/** Texto que la interfaz muestra para indicar de dónde salen los datos. */
export const descripcionFuente = usaApiReal ? 'API Laravel' : 'JSON estático (simulación de API)';

/**
 * Descarga los activos y devuelve un arreglo.
 *
 * @param {AbortSignal} [senal] Permite cancelar la petición si el componente se desmonta.
 * @returns {Promise<Array<object>>}
 * @throws {Error} Si la respuesta no es correcta o no tiene el formato esperado.
 */
export async function obtenerActivos(senal) {
  // BASE_URL respeta la ruta base de Vite (normalmente "/").
  const url = usaApiReal
    ? `${URL_API.replace(/\/$/, '')}/entidades`
    : `${import.meta.env.BASE_URL}data/activos.json`;

  let respuesta;
  try {
    respuesta = await fetch(url, {
      signal: senal,
      headers: { Accept: 'application/json' },
    });
  } catch (error) {
    // Una cancelación no es un fallo: se propaga tal cual para que el componente la ignore.
    if (error.name === 'AbortError') {
      throw error;
    }
    // fetch solo lanza error cuando no hay conexión (servidor apagado, red caída, CORS).
    throw new Error('No se pudo conectar con el origen de datos.');
  }

  // fetch no lanza error con códigos 4xx o 5xx: hay que comprobarlo a mano.
  if (!respuesta.ok) {
    throw new Error(`El servidor respondió con el código ${respuesta.status}.`);
  }

  let cuerpo;
  try {
    cuerpo = await respuesta.json();
  } catch {
    throw new Error('La respuesta no es un JSON válido.');
  }

  // La API de Laravel devuelve { data: [...] }; el JSON estático devuelve [...] directamente.
  const activos = Array.isArray(cuerpo) ? cuerpo : cuerpo?.data;

  if (!Array.isArray(activos)) {
    throw new Error('La respuesta no contiene una lista de activos.');
  }

  return activos;
}
