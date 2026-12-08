/**
 * Etiqueta visual del estado de un activo.
 * Combina color, un punto y texto, para que el estado no dependa solo del color.
 *
 * @param {{estado: 'activo' | 'inactivo'}} props
 */
function EtiquetaEstado({ estado }) {
  const texto = estado === 'activo' ? 'Activo' : 'Inactivo';

  return (
    <span className={`etiqueta-estado etiqueta-estado--${estado}`}>
      {/* El punto es decorativo: aria-hidden evita que el lector de pantalla lo anuncie. */}
      <span className="etiqueta-estado__punto" aria-hidden="true" />
      {texto}
    </span>
  );
}

export default EtiquetaEstado;
