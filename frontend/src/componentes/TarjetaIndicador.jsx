/**
 * Tarjeta de indicador del panel (por ejemplo, «Activos: 9»).
 *
 * @param {{
 *   titulo: string,
 *   valor: number,
 *   detalle: string,
 *   variante: 'total' | 'activo' | 'inactivo' | 'aviso'
 * }} props La variante solo cambia el color del borde.
 */
function TarjetaIndicador({ titulo, valor, detalle, variante }) {
  return (
    <article className={`tarjeta-indicador tarjeta-indicador--${variante}`}>
      <h3 className="tarjeta-indicador__titulo">{titulo}</h3>
      <p className="tarjeta-indicador__valor">{valor}</p>
      <p className="tarjeta-indicador__detalle">{detalle}</p>
    </article>
  );
}

export default TarjetaIndicador;
