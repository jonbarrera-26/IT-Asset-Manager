import { useEffect, useState } from 'react';
import EstadoCarga from './EstadoCarga.jsx';
import FiltroEstado from './FiltroEstado.jsx';
import ListaActivos from './ListaActivos.jsx';
import MensajeError from './MensajeError.jsx';
import TarjetaIndicador from './TarjetaIndicador.jsx';
import { obtenerActivos } from '../servicios/obtenerActivos.js';
import { contarActivos, filtrarPorEstado, FILTROS } from '../utilidades/activos.js';

/**
 * Componente principal de la sección 3: carga los activos y los muestra
 * con un filtro por estado.
 *
 * - useState guarda los datos, el estado de carga, el error y el filtro elegido.
 * - useEffect descarga los datos al montar el componente y cada vez que se pulsa «Reintentar».
 */
function InventarioActivos() {
  const [activos, setActivos] = useState([]);
  const [cargando, setCargando] = useState(true);
  const [error, setError] = useState(null);
  const [filtro, setFiltro] = useState(FILTROS.TODOS);
  // Cada vez que cambia, useEffect vuelve a ejecutarse y repite la carga.
  const [intento, setIntento] = useState(0);

  useEffect(() => {
    // AbortController cancela la petición si el componente se desmonta antes de que termine.
    const controlador = new AbortController();

    obtenerActivos(controlador.signal)
      .then((datos) => {
        setActivos(datos);
        setError(null);
      })
      .catch((errorCarga) => {
        // Una petición cancelada no es un error que deba ver el usuario.
        if (errorCarga.name !== 'AbortError') {
          setError(errorCarga.message);
        }
      })
      .finally(() => {
        if (!controlador.signal.aborted) {
          setCargando(false);
        }
      });

    // Función de limpieza: React la ejecuta al desmontar o antes de repetir el efecto.
    return () => controlador.abort();
  }, [intento]);

  /** Vuelve a mostrar el indicador de carga y repite la petición. */
  function reintentar() {
    setCargando(true);
    setError(null);
    setIntento((valorAnterior) => valorAnterior + 1);
  }

  // Valores derivados: se calculan en cada renderizado a partir del estado.
  const contadores = contarActivos(activos);
  const activosFiltrados = filtrarPorEstado(activos, filtro);

  if (cargando) {
    return <EstadoCarga />;
  }

  if (error) {
    return <MensajeError mensaje={error} onReintentar={reintentar} />;
  }

  return (
    <>
      {/* Tarjetas de indicadores (sección 4). Usan los mismos contadores que el filtro. */}
      <section id="resumen" className="resumen" aria-labelledby="titulo-resumen">
        <h2 id="titulo-resumen" className="seccion-titulo">
          Resumen
        </h2>
        <div className="resumen__tarjetas">
          <TarjetaIndicador titulo="Total de activos" valor={contadores.total} detalle="Registrados en el inventario" variante="total" />
          <TarjetaIndicador titulo="Activos" valor={contadores.activos} detalle="En uso actualmente" variante="activo" />
          <TarjetaIndicador titulo="Inactivos" valor={contadores.inactivos} detalle="Fuera de servicio o de baja" variante="inactivo" />
          <TarjetaIndicador titulo="Sin descripción" valor={contadores.sinDescripcion} detalle="Registros por completar" variante="aviso" />
        </div>
      </section>

      <section id="inventario" className="inventario" aria-labelledby="titulo-inventario">
        <div className="inventario__barra">
          <h2 id="titulo-inventario" className="seccion-titulo">
            Inventario de activos
          </h2>
          <FiltroEstado filtro={filtro} onCambiar={setFiltro} contadores={contadores} />
        </div>

        {/* aria-live anuncia el nuevo total cuando cambia el filtro. */}
        <p className="inventario__resumen" aria-live="polite">
          Mostrando {activosFiltrados.length} de {contadores.total} activos
        </p>

        <ListaActivos activos={activosFiltrados} />
      </section>
    </>
  );
}

export default InventarioActivos;
