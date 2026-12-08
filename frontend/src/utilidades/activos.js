/**
 * Funciones puras para trabajar con la lista de activos.
 * No dependen de React, por eso son fáciles de probar y reutilizar.
 */

/** Valores posibles del filtro. "todos" muestra la lista completa. */
export const FILTROS = {
  TODOS: 'todos',
  ACTIVO: 'activo',
  INACTIVO: 'inactivo',
};

/**
 * Devuelve los activos que coinciden con el filtro, sin modificar el arreglo original.
 *
 * @param {Array<object>} activos
 * @param {string} filtro "todos", "activo" o "inactivo".
 */
export function filtrarPorEstado(activos, filtro) {
  if (filtro === FILTROS.TODOS) {
    return activos;
  }
  // filter crea un arreglo nuevo con los elementos que cumplen la condición.
  return activos.filter((activo) => activo.estado === filtro);
}

/**
 * Indica si a un activo le falta la descripción (nula, vacía o solo espacios).
 * Es el mismo criterio que usa el script Python del informe.
 */
export function faltaDescripcion(activo) {
  return activo.descripcion == null || activo.descripcion.trim() === '';
}

/**
 * Calcula los contadores que muestran los filtros y las tarjetas de indicadores.
 *
 * @returns {{total: number, activos: number, inactivos: number, sinDescripcion: number}}
 */
export function contarActivos(activos) {
  return {
    total: activos.length,
    activos: activos.filter((activo) => activo.estado === FILTROS.ACTIVO).length,
    inactivos: activos.filter((activo) => activo.estado === FILTROS.INACTIVO).length,
    sinDescripcion: activos.filter(faltaDescripcion).length,
  };
}

// Formateador de fechas en español. Se usa UTC para que la fecha no cambie según la zona horaria del equipo.
const formateadorFecha = new Intl.DateTimeFormat('es', {
  day: '2-digit',
  month: 'short',
  year: 'numeric',
  timeZone: 'UTC',
});

/**
 * Convierte una fecha ISO (2026-01-15T09:00:00Z) en texto legible (15 ene 2026).
 * Si la fecha no es válida, devuelve el texto original.
 */
export function formatearFecha(fechaIso) {
  const fecha = new Date(fechaIso);
  return Number.isNaN(fecha.getTime()) ? String(fechaIso) : formateadorFecha.format(fecha);
}
