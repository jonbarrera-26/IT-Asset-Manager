// Pruebas del panel de control (sección 4): estructura, navegación e indicadores.
import { render, screen, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { vi } from 'vitest';
import App from '../App.jsx';
import datosJson from '../../public/data/activos.json';

beforeEach(() => {
  vi.stubGlobal('fetch', vi.fn(() => Promise.resolve({ ok: true, status: 200, json: () => Promise.resolve(datosJson) })));
});

describe('Panel de control', () => {
  it('tiene encabezado, navegación y contenido principal', async () => {
    render(<App />);

    expect(screen.getByRole('banner')).toHaveTextContent('IT Asset Manager');
    expect(screen.getByRole('banner')).toHaveTextContent('JSON estático');
    expect(screen.getByRole('navigation', { name: 'Navegación principal' })).toBeInTheDocument();
    expect(screen.getByRole('main')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Saltar al contenido' })).toHaveAttribute('href', '#contenido-principal');
    await screen.findByText('Mostrando 15 de 15 activos');
  });

  it('marca como seleccionado el elemento de navegación pulsado', async () => {
    const usuario = userEvent.setup();
    render(<App />);
    const navegacion = screen.getByRole('navigation', { name: 'Navegación principal' });
    const resumen = within(navegacion).getByRole('link', { name: 'Resumen' });
    const inventario = within(navegacion).getByRole('link', { name: 'Inventario' });

    expect(resumen).toHaveAttribute('aria-current', 'location');
    expect(inventario).not.toHaveAttribute('aria-current');

    await usuario.click(inventario);

    expect(inventario).toHaveAttribute('aria-current', 'location');
    expect(resumen).not.toHaveAttribute('aria-current');
  });

  it('muestra las tarjetas de indicadores con los contadores', async () => {
    render(<App />);
    const resumen = await screen.findByRole('region', { name: 'Resumen' });

    const valorDe = (titulo) =>
      within(resumen).getByRole('heading', { name: titulo }).nextElementSibling.textContent;

    expect(valorDe('Total de activos')).toBe('15');
    expect(valorDe('Activos')).toBe('9');
    expect(valorDe('Inactivos')).toBe('6');
    expect(valorDe('Sin descripción')).toBe('4');
  });
});
