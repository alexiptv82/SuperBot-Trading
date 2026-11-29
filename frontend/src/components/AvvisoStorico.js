import React from 'react';
import { Link, useLocation } from 'react-router-dom';

// Sulle pagine dei bot dismessi il 29/11/2026: chiaro che sono STORICO, non bot operativi.
const NON_STORICO = ['/evolution-x', '/settings', '/supervisor', '/live'];

export const eStorico = pathname => !NON_STORICO.some(p => pathname === p || pathname.startsWith(`${p}/`)) && pathname !== '/';

export default function AvvisoStorico() {
  const { pathname } = useLocation();
  if (!eStorico(pathname)) return null;
  return <div role="note" data-testid="avviso-storico" style={{ margin: '8px 16px 0', padding: '10px 14px', borderRadius: 12,
    background: '#2a2415', border: '1px solid #a1813a', color: '#fde7b0', fontSize: 13, lineHeight: 1.45, maxWidth: 648,
    marginLeft: 'auto', marginRight: 'auto', boxSizing: 'border-box' }}>
    <b>Storico</b> · bot dismessi il 29/11/2026: dati conservati in sola consultazione, nessuna attività e nessun comando.
    Il bot operativo è <Link to="/evolution-x" style={{ color: '#5eead4', fontWeight: 700 }}>Evolution X</Link>.
  </div>;
}
