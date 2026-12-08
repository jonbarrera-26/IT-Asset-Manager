import { FILTROS } from '../utilidades/activos.js';

/**
 * Botones para filtrar la lista por estado: todos, activos o inactivos.
 * Cada botón muestra cuántos activos hay en esa categoría.
 *
 * @param {{
 *   filtro: string,
 *   onCambiar: (filtro: string) => void,
 *   contadores: {total: number, activos: number, inactivos: number}
 * }} props
 */
function FiltroEstado({ filtro, onCambiar, contadores }) {
  // Opciones del filtro con su texto y su contador.
  const opciones = [
    { valor: FILTROS.TODOS, texto: 'Todos', cantidad: contadores.total },
    { valor: FILTROS.ACTIVO, texto: 'Activos', cantidad: contadores.activos },
    { valor: FILTROS.INACTIVO, texto: 'Inactivos', cantidad: contadores.inactivos },
  ];

  return (
    // role="group" con aria-label agrupa los botones para los lectores de pantalla.
    <div className="filtro-estado" role="group" aria-label="Filtrar por estado">
      {opciones.map((opcion) => (
        <button
          key={opcion.valor}
          type="button"
          className="filtro-estado__boton"
          // aria-pressed comunica qué botón está seleccionado.
          aria-pressed={filtro === opcion.valor}
          onClick={() => onCambiar(opcion.valor)}
        >
          {/* El espacio separa texto y número en el nombre accesible («Activos 9»). */}
          {opcion.texto}{' '}
          <span className="filtro-estado__contador">{opcion.cantidad}</span>
        </button>
      ))}
    </div>
  );
}

export default FiltroEstado;
