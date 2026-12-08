// Pruebas de las funciones puras de utilidades/activos.js.
import { contarActivos, faltaDescripcion, filtrarPorEstado, FILTROS, formatearFecha } from '../utilidades/activos.js';

const activos = [
  { id: 1, nombre: 'A', descripcion: 'Texto', estado: 'activo' },
  { id: 2, nombre: 'B', descripcion: '', estado: 'inactivo' },
  { id: 3, nombre: 'C', descripcion: null, estado: 'activo' },
  { id: 4, nombre: 'D', descripcion: '   ', estado: 'inactivo' },
];

describe('filtrarPorEstado', () => {
  it('con "todos" devuelve todos los activos', () => {
    expect(filtrarPorEstado(activos, FILTROS.TODOS)).toHaveLength(4);
  });

  it('con "activo" devuelve solo los activos', () => {
    expect(filtrarPorEstado(activos, FILTROS.ACTIVO).map((a) => a.id)).toEqual([1, 3]);
  });

  it('con "inactivo" devuelve solo los inactivos', () => {
    expect(filtrarPorEstado(activos, FILTROS.INACTIVO).map((a) => a.id)).toEqual([2, 4]);
  });

  it('no modifica el arreglo original', () => {
    const copia = structuredClone(activos);
    filtrarPorEstado(activos, FILTROS.ACTIVO);
    expect(activos).toEqual(copia);
  });
});

describe('contarActivos y faltaDescripcion', () => {
  it('cuenta totales, estados y descripciones faltantes', () => {
    expect(contarActivos(activos)).toEqual({ total: 4, activos: 2, inactivos: 2, sinDescripcion: 3 });
  });

  it('considera faltante una descripción nula, vacía o con espacios', () => {
    expect(activos.map(faltaDescripcion)).toEqual([false, true, true, true]);
  });

  it('con una lista vacía todos los contadores son 0', () => {
    expect(contarActivos([])).toEqual({ total: 0, activos: 0, inactivos: 0, sinDescripcion: 0 });
  });
});

describe('formatearFecha', () => {
  it('formatea una fecha ISO en español y en UTC', () => {
    expect(formatearFecha('2026-01-15T09:00:00Z')).toMatch(/15.*ene.*2026/);
  });

  it('devuelve el texto original si la fecha no es válida', () => {
    expect(formatearFecha('no es fecha')).toBe('no es fecha');
  });
});
