/**
 * Mensaje de error con un botón para volver a intentar la carga.
 * role="alert" hace que los lectores de pantalla lo anuncien de inmediato.
 *
 * @param {{mensaje: string, onReintentar: () => void}} props
 */
function MensajeError({ mensaje, onReintentar }) {
  return (
    <div className="mensaje-error" role="alert">
      <p className="mensaje-error__titulo">No se pudieron cargar los activos.</p>
      <p className="mensaje-error__detalle">{mensaje}</p>
      <button type="button" className="boton" onClick={onReintentar}>
        Reintentar
      </button>
    </div>
  );
}

export default MensajeError;
