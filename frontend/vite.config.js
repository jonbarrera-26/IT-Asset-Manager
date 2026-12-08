// Configuración de Vite (servidor de desarrollo y compilación) y de Vitest (pruebas).
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  // Plugin oficial que permite usar JSX y recarga rápida de componentes.
  plugins: [react()],
  server: {
    port: 5173,
  },
  test: {
    // jsdom simula un navegador para poder renderizar componentes en las pruebas.
    environment: 'jsdom',
    // Archivo que se ejecuta antes de las pruebas (añade comparaciones como toBeInTheDocument).
    setupFiles: './src/pruebas/configuracion.js',
    // Permite usar describe, it y expect sin importarlos en cada archivo.
    globals: true,
  },
});
