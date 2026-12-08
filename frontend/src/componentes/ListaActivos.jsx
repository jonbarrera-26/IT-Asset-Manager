import TarjetaActivo from './TarjetaActivo.jsx';

/**
 * Lista de activos tecnológicos.
 * Si no hay elementos, muestra un mensaje en lugar de una lista vacía.
 *
 * @param {{activos: Array<object>}} props
 */
function ListaActivos({ activos }) {
  if (activos.length === 0) {
    return (
      <p className="mensaje-vacio" role="status">
        No hay activos que coincidan con el filtro seleccionado.
      </p>
    );
  }

  return (
    <ul className="lista-activos" aria-label="Activos tecnológicos">
      {activos.map((activo) => (
        // key ayuda a React a identificar cada elemento entre renderizados.
        <li key={activo.id} className="lista-activos__elemento">
          <TarjetaActivo activo={activo} />
        </li>
      ))}
    </ul>
  );
}

export default ListaActivos;
