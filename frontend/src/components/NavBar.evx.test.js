import React from 'react';
import { createRoot } from 'react-dom/client';
import { act } from 'react-dom/test-utils';
import { MemoryRouter } from 'react-router-dom';
import { AppProvider } from '../AppContext';
import { TopBar, EVX_URL } from './NavBar';

// Evolution X: il menu apre soltanto il connettore locale del telefono, in una scheda separata. Le voci esistenti restano.
test('il menu apre Evolution X tramite il connettore locale, senza toccare le altre voci', () => {
  const box = document.createElement('div');
  document.body.appendChild(box);
  const root = createRoot(box);
  act(() => { root.render(<AppProvider><MemoryRouter><TopBar onLogout={() => {}} /></MemoryRouter></AppProvider>); });
  act(() => { box.querySelector('button[aria-label="Menu"]').click(); });
  const link = [...box.querySelectorAll('#app-menu a')];
  expect(link).toHaveLength(1);
  expect(link[0].textContent).toContain('Evolution X');
  expect(EVX_URL).toBe('http://127.0.0.1:8765/');
  expect(link[0].getAttribute('href')).toBe('http://127.0.0.1:8765/');
  expect(link[0].getAttribute('target')).toBe('_blank');
  expect(link[0].getAttribute('rel')).toBe('noopener noreferrer');
  const labels = [...box.querySelectorAll('#app-menu button')].map(b => b.textContent);
  expect(labels).toEqual(['Impostazioni', 'Agenti e supervisione', 'Modalità LIVE (sola consultazione)', 'Esci', 'Chiudi il menu']);
  // restyling SuperBot EVX: marchio con il logo e icone vettoriali decorative, stesse voci e stesso ordine
  expect(box.textContent).toContain('SuperBot');
  expect(box.textContent).toContain('EVX');
  expect(box.querySelectorAll('#app-menu button svg[aria-hidden="true"]')).toHaveLength(5);
  act(() => { root.unmount(); });
  box.remove();
});
