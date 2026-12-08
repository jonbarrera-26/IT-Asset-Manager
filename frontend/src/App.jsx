import { useState } from 'react';
import BarraLateral from './componentes/BarraLateral.jsx';
import Encabezado from './componentes/Encabezado.jsx';
import InventarioActivos from './componentes/InventarioActivos.jsx';
import { descripcionFuente } from './servicios/obtenerActivos.js';
import './estilos/dashboard.css';

// Secciones del panel a las que lleva la barra lateral.
const SECCIONES = [
  { id: 'resumen', texto: 'Resumen' },
  { id: 'inventario', texto: 'Inventario' },
];

/**
 * Componente raíz: estructura del panel de control (sección 4).
 * Encabezado arriba, barra lateral a la izquierda y contenido principal a la derecha.
 * En celulares la barra lateral pasa a ser una fila de enlaces bajo el encabezado.
 */
function App() {
  // Sección marcada como seleccionada en la barra lateral.
  const [seccionActiva, setSeccionActiva] = useState(SECCIONES[0].id);

  return (
    <div className="panel">
      {/* Enlace oculto que aparece al tabular: permite saltar directamente al contenido. */}
      <a className="saltar-contenido" href="#contenido-principal">
        Saltar al contenido
      </a>

      <Encabezado fuenteDatos={descripcionFuente} />

      <BarraLateral secciones={SECCIONES} seccionActiva={seccionActiva} onSeleccionar={setSeccionActiva} />

      {/* tabIndex={-1} permite mover el foco aquí con el enlace «Saltar al contenido». */}
      <main id="contenido-principal" className="panel__contenido" tabIndex={-1}>
        <InventarioActivos />
      </main>
    </div>
  );
}

export default App;
