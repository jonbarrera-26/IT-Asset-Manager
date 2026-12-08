/**
 * Indicador de carga mientras se obtienen los datos.
 * role="status" hace que los lectores de pantalla anuncien el mensaje.
 */
function EstadoCarga() {
  return (
    <div className="estado-carga" role="status">
      <span className="estado-carga__indicador" aria-hidden="true" />
      Cargando activos…
    </div>
  );
}

export default EstadoCarga;
