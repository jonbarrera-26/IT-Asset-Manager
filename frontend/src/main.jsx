// Punto de entrada de la aplicación: monta el componente App en el elemento #root.
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import App from './App.jsx';
import './estilos/base.css';

createRoot(document.getElementById('root')).render(
  // StrictMode ayuda a detectar problemas durante el desarrollo (no afecta a producción).
  <StrictMode>
    <App />
  </StrictMode>,
);
