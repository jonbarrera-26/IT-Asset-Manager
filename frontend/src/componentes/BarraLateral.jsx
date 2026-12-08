/**
 * Barra lateral de navegación del panel.
 *
 * Cada enlace lleva a una sección de la página (#resumen o #inventario).
 * El elemento seleccionado se marca con aria-current, que además sirve
 * como selector CSS para resaltarlo.
 *
 * @param {{
 *   secciones: Array<{id: string, texto: string}>,
 *   seccionActiva: string,
 *   onSeleccionar: (id: string) => void
 * }} props
 */
function BarraLateral({ secciones, seccionActiva, onSeleccionar }) {
  return (
    <nav className="barra-lateral" aria-label="Navegación principal">
      <ul className="barra-lateral__lista">
        {secciones.map((seccion) => (
          <li key={seccion.id}>
            <a
              href={`#${seccion.id}`}
              className="barra-lateral__enlace"
              // "location" indica el lugar actual dentro de la página.
              aria-current={seccionActiva === seccion.id ? 'location' : undefined}
              onClick={() => onSeleccionar(seccion.id)}
            >
              {seccion.texto}
            </a>
          </li>
        ))}
      </ul>
    </nav>
  );
}

export default BarraLateral;
