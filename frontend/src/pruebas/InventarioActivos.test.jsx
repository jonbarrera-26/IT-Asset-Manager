// Pruebas de renderizado y filtrado del componente InventarioActivos.
// fetch se sustituye por una función simulada para no depender de la red.
import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { vi } from 'vitest';
import InventarioActivos from '../componentes/InventarioActivos.jsx';
// Datos reales del JSON estático que usa la aplicación (15 activos: 9 activos y 6 inactivos).
import datosJson from '../../public/data/activos.json';

/** Crea una respuesta de fetch correcta con el cuerpo indicado. */
function respuestaCorrecta(cuerpo) {
  return Promise.resolve({ ok: true, status: 200, json: () => Promise.resolve(cuerpo) });
}

/** Sustituye fetch por una función simulada y la devuelve. */
function simularFetch(implementacion) {
  const fetchSimulado = vi.fn(implementacion);
  vi.stubGlobal('fetch', fetchSimulado);
  return fetchSimulado;
}

/** Devuelve los nombres de los activos que aparecen en la lista. */
function nombresVisibles() {
  const lista = screen.getByRole('list', { name: 'Activos tecnológicos' });
  return within(lista).getAllByRole('heading', { level: 3 }).map((titulo) => titulo.textContent);
}

describe('InventarioActivos', () => {
  it('muestra el indicador de carga y luego los activos del JSON estático', async () => {
    const fetchSimulado = simularFetch(() => respuestaCorrecta(datosJson));

    render(<InventarioActivos />);

    expect(screen.getByRole('status')).toHaveTextContent('Cargando activos');
    expect(await screen.findByText('Mostrando 15 de 15 activos')).toBeInTheDocument();
    expect(nombresVisibles()).toHaveLength(15);
    // El modo predeterminado lee el archivo JSON estático.
    expect(fetchSimulado).toHaveBeenCalledWith('/data/activos.json', expect.any(Object));
  });

  it('renderiza nombre, estado, descripción y el texto de descripción faltante', async () => {
    simularFetch(() => respuestaCorrecta(datosJson));
    render(<InventarioActivos />);

    const tarjeta = (await screen.findByRole('article', { name: 'Servidor de aplicaciones SRV-001' }));
    expect(within(tarjeta).getByText('Activo')).toBeInTheDocument();
    expect(within(tarjeta).getByText(/Servidor en rack de 1U/)).toBeInTheDocument();

    const sinDescripcion = screen.getByRole('article', { name: 'Almacenamiento en red NAS-001' });
    expect(within(sinDescripcion).getByText('Sin descripción')).toBeInTheDocument();
  });

  it('muestra los contadores en los botones del filtro', async () => {
    simularFetch(() => respuestaCorrecta(datosJson));
    render(<InventarioActivos />);

    expect(await screen.findByRole('button', { name: 'Todos 15' })).toHaveAttribute('aria-pressed', 'true');
    expect(screen.getByRole('button', { name: 'Activos 9' })).toHaveAttribute('aria-pressed', 'false');
    expect(screen.getByRole('button', { name: 'Inactivos 6' })).toBeInTheDocument();
  });

  it('filtra por activos, inactivos y vuelve a mostrar todos', async () => {
    const usuario = userEvent.setup();
    simularFetch(() => respuestaCorrecta(datosJson));
    render(<InventarioActivos />);

    await usuario.click(await screen.findByRole('button', { name: /^Activos/ }));
    expect(screen.getByText('Mostrando 9 de 15 activos')).toBeInTheDocument();
    expect(screen.getAllByText('Activo')).toHaveLength(9);
    expect(screen.queryByText('Inactivo')).not.toBeInTheDocument();
    expect(screen.getByRole('button', { name: /^Activos/ })).toHaveAttribute('aria-pressed', 'true');

    await usuario.click(screen.getByRole('button', { name: /^Inactivos/ }));
    expect(screen.getByText('Mostrando 6 de 15 activos')).toBeInTheDocument();
    expect(screen.getAllByText('Inactivo')).toHaveLength(6);
    expect(screen.queryByText('Activo')).not.toBeInTheDocument();

    await usuario.click(screen.getByRole('button', { name: /^Todos/ }));
    expect(nombresVisibles()).toHaveLength(15);
  });

  it('muestra un mensaje cuando el filtro no tiene resultados', async () => {
    const usuario = userEvent.setup();
    const soloActivos = datosJson.filter((activo) => activo.estado === 'activo');
    simularFetch(() => respuestaCorrecta(soloActivos));
    render(<InventarioActivos />);

    await usuario.click(await screen.findByRole('button', { name: /^Inactivos/ }));

    expect(screen.getByText('No hay activos que coincidan con el filtro seleccionado.')).toBeInTheDocument();
    expect(screen.queryByRole('list', { name: 'Activos tecnológicos' })).not.toBeInTheDocument();
  });

  it('muestra el mensaje vacío si el JSON no contiene activos', async () => {
    simularFetch(() => respuestaCorrecta([]));
    render(<InventarioActivos />);

    expect(await screen.findByText('No hay activos que coincidan con el filtro seleccionado.')).toBeInTheDocument();
    expect(screen.getByText('Mostrando 0 de 0 activos')).toBeInTheDocument();
  });

  it('muestra un error si el servidor responde con un código de error', async () => {
    simularFetch(() => Promise.resolve({ ok: false, status: 500, json: () => Promise.resolve({}) }));
    render(<InventarioActivos />);

    const alerta = await screen.findByRole('alert');
    expect(alerta).toHaveTextContent('No se pudieron cargar los activos.');
    expect(alerta).toHaveTextContent('El servidor respondió con el código 500.');
  });

  it('muestra un error de conexión y permite reintentar con éxito', async () => {
    const usuario = userEvent.setup();
    const fetchSimulado = simularFetch(() => Promise.reject(new TypeError('Failed to fetch')));
    render(<InventarioActivos />);

    expect(await screen.findByRole('alert')).toHaveTextContent('No se pudo conectar con el origen de datos.');

    // El segundo intento responde bien.
    fetchSimulado.mockImplementation(() => respuestaCorrecta(datosJson));
    await usuario.click(screen.getByRole('button', { name: 'Reintentar' }));

    expect(await screen.findByText('Mostrando 15 de 15 activos')).toBeInTheDocument();
    expect(fetchSimulado).toHaveBeenCalledTimes(2);
  });

  it('muestra un error si la respuesta no tiene el formato esperado', async () => {
    simularFetch(() => respuestaCorrecta({ mensaje: 'sin lista' }));
    render(<InventarioActivos />);

    expect(await screen.findByRole('alert')).toHaveTextContent('La respuesta no contiene una lista de activos.');
  });

  it('acepta el formato de la API de Laravel ({ data: [...] })', async () => {
    simularFetch(() => respuestaCorrecta({ data: datosJson.slice(0, 2) }));
    render(<InventarioActivos />);

    expect(await screen.findByText('Mostrando 2 de 2 activos')).toBeInTheDocument();
  });
});
