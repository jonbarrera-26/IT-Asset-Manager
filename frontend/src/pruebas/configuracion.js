// Se ejecuta antes de cada archivo de pruebas (ver vite.config.js).
// Añade comparaciones para el DOM, como toBeInTheDocument() o toHaveAttribute().
import '@testing-library/jest-dom/vitest';
import { cleanup } from '@testing-library/react';
import { afterEach, vi } from 'vitest';

// Después de cada prueba: desmonta los componentes y restaura las funciones simuladas (fetch).
afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});
