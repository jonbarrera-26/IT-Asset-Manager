/**
 * Encabezado del panel: nombre del sistema y origen de los datos.
 *
 * @param {{fuenteDatos: string}} props Texto que indica de dónde salen los datos.
 */
function Encabezado({ fuenteDatos }) {
  return (
    <header className="encabezado">
      <div className="encabezado__marca">
        {/* Logotipo sencillo hecho con CSS; es decorativo. */}
        <span className="encabezado__logo" aria-hidden="true">IT</span>
        <div>
          <h1 className="encabezado__titulo">IT Asset Manager</h1>
          <p className="encabezado__subtitulo">Gestión de activos tecnológicos</p>
        </div>
      </div>
      <p className="encabezado__fuente">
        Fuente de datos: <strong>{fuenteDatos}</strong>
      </p>
    </header>
  );
}

export default Encabezado;
