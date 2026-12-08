import EtiquetaEstado from './EtiquetaEstado.jsx';
import { faltaDescripcion, formatearFecha } from '../utilidades/activos.js';

/**
 * Tarjeta con la información de un activo tecnológico.
 *
 * @param {{activo: {id: number, nombre: string, descripcion: string | null, estado: string, fecha_creacion: string}}} props
 */
function TarjetaActivo({ activo }) {
  const sinDescripcion = faltaDescripcion(activo);

  return (
    <article className="tarjeta-activo" aria-labelledby={`activo-${activo.id}`}>
      <header className="tarjeta-activo__cabecera">
        <h3 id={`activo-${activo.id}`} className="tarjeta-activo__nombre">
          {activo.nombre}
        </h3>
        <EtiquetaEstado estado={activo.estado} />
      </header>

      {/* Si falta la descripción se muestra un texto atenuado en lugar de dejar el hueco vacío. */}
      <p className={sinDescripcion ? 'tarjeta-activo__descripcion tarjeta-activo__descripcion--vacia' : 'tarjeta-activo__descripcion'}>
        {sinDescripcion ? 'Sin descripción' : activo.descripcion}
      </p>

      <footer className="tarjeta-activo__pie">
        <span>ID {activo.id}</span>
        <span>
          Alta: <time dateTime={activo.fecha_creacion}>{formatearFecha(activo.fecha_creacion)}</time>
        </span>
      </footer>
    </article>
  );
}

export default TarjetaActivo;
