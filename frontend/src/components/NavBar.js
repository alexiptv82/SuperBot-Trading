import React, { useEffect, useState } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { Archive, Bot, Brain, CandlestickChart, CircleDot, LayoutDashboard, LogOut, Menu, Radar, Settings, Trophy,
  TrendingUp, X } from 'lucide-react';
import { useAppMode } from '../AppContext';

// SuperBot EVX (restyling 30/11/2026): icone vettoriali coordinate (lucide), marchio con il logo, verde smeraldo e oro.
// Solo grafica: percorsi, voci, etichette e comportamento invariati.
const LOGO = `${process.env.PUBLIC_URL || ''}/brand/superbot-evx-logo.webp`;
const ICON = { size: 22, strokeWidth: 2, 'aria-hidden': true };
const MENU_ICON = { size: 20, strokeWidth: 2, 'aria-hidden': true };

// Barra principale: Evolution X (il bot operativo, sezione principale) e lo STORICO dei bot dismessi il 29/11/2026
// (Brain, Trade, Performance, Archivio: sola consultazione). Impostazioni, strumenti tecnici, modalita' LIVE ed Esci
// stanno nel menu separato in alto (TopBar). Nessuna pagina o dato storico e' stato eliminato.
export const PAPER_TABS = [
  { path: '/evolution-x', Icon: Bot, label: 'Evo X' },          // nome intero nella pagina; 5 schede a 360 px
  { path: '/brain-unico', Icon: Brain, label: 'Brain' },
  { path: '/trades', Icon: CandlestickChart, label: 'Trade' },
  { path: '/performance', Icon: TrendingUp, label: 'Risultati' },
  { path: '/archivio', Icon: Archive, label: 'Archivio' },
];

const LIVE_TABS = [
  { path: '/live', Icon: LayoutDashboard, label: 'Dashboard' },
  { path: '/live/trades', Icon: CandlestickChart, label: 'Trade' },
  { path: '/live/performance', Icon: Trophy, label: 'Performance' },
];

// Evolution X (solo PAPER, separato dal Brain): la dashboard resta nella rete privata Tailscale. L'app apre soltanto
// il connettore locale del telefono, che verifica TLS sul nome originale: nessun dato EVX passa da questo sito.
export const EVX_URL = process.env.REACT_APP_EVX_URL || 'http://127.0.0.1:8765/';

// Pagine storiche: tengono acceso il tab Archivio
const ARCHIVE_PREFIXES = ['/archivio', '/overview', '/classic', '/brain-unico/rc1', '/compare', '/arena', '/brain/archive'];

export const isActive = (tabPath, pathname) => {
  if (tabPath === '/archivio') return ARCHIVE_PREFIXES.some(p => pathname === p || pathname.startsWith(`${p}/`));
  if (tabPath === '/brain-unico') return pathname === '/brain-unico';
  if (tabPath === '/evolution-x') return pathname === '/evolution-x';
  return pathname === tabPath;
};

export default function NavBar() {
  const nav = useNavigate();
  const loc = useLocation();
  const { mode } = useAppMode();
  const isLive = mode === 'live';
  const tabs = isLive ? LIVE_TABS : PAPER_TABS;
  const hi = isLive ? '#f87171' : '#34d3a0';
  return <nav aria-label="Navigazione principale" style={{
    position: 'fixed', bottom: 0, left: 0, right: 0, zIndex: 100, display: 'flex', gap: 4,
    background: 'linear-gradient(180deg, rgba(10,18,32,0.94) 0%, rgba(5,10,20,0.98) 100%)', backdropFilter: 'blur(12px)',
    WebkitBackdropFilter: 'blur(12px)', borderTop: '1px solid #1e2e44', boxShadow: '0 -10px 30px -18px rgba(16,185,129,0.45)',
    padding: '6px 8px calc(6px + env(safe-area-inset-bottom))' }}>
    {tabs.map(t => {
      const active = isActive(t.path, loc.pathname);
      return <button key={t.path} type="button" onClick={() => nav(t.path)} aria-current={active ? 'page' : undefined}
        style={{ flex: 1, minWidth: 0, minHeight: 52, padding: '6px 0', borderRadius: 14, border: 'none', cursor: 'pointer',
          background: active ? `linear-gradient(180deg, ${hi}2e 0%, ${hi}12 100%)` : 'none',
          boxShadow: active ? `inset 0 0 0 1px ${hi}40` : 'none', color: active ? hi : '#9db0c6', fontSize: 12,
          fontWeight: active ? 800 : 600, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 3,
          WebkitTapHighlightColor: 'transparent', transition: 'background 0.15s ease, color 0.15s ease' }}>
        <t.Icon {...ICON} style={{ display: 'block', filter: active ? `drop-shadow(0 0 6px ${hi}66)` : 'none' }} />
        <span>{t.label}</span>
      </button>;
    })}
  </nav>;
}

// Barra superiore: marchio, modalita' e menu separato (Impostazioni, Agenti, LIVE, Esci).
export function TopBar({ onLogout }) {
  const nav = useNavigate();
  const loc = useLocation();
  const { mode, toggleMode } = useAppMode();
  const [open, setOpen] = useState(false);
  const isLive = mode === 'live';
  useEffect(() => { setOpen(false); }, [loc.pathname]);
  useEffect(() => {
    if (!open) return undefined;
    const esc = e => { if (e.key === 'Escape') setOpen(false); };
    window.addEventListener('keydown', esc);
    return () => window.removeEventListener('keydown', esc);
  }, [open]);
  const go = path => { setOpen(false); nav(path); };
  const switchMode = () => { setOpen(false); toggleMode(); nav(isLive ? '/evolution-x' : '/live'); };
  const item = { display: 'flex', alignItems: 'center', gap: 12, width: '100%', minHeight: 52, padding: '12px 16px',
    background: 'none', border: 'none', borderBottom: '1px solid #1e2e44', color: '#f3f6fb', fontSize: 16, cursor: 'pointer',
    textAlign: 'left', font: 'inherit' };
  const ico = { display: 'flex', flex: 'none', color: '#34d3a0' };
  return <>
    <div style={{ position: 'sticky', top: 0, zIndex: 90, display: 'flex', alignItems: 'center', justifyContent: 'space-between',
      gap: 8, padding: 'calc(8px + env(safe-area-inset-top)) 14px 8px', background: 'rgba(5,10,20,0.86)', backdropFilter: 'blur(12px)',
      WebkitBackdropFilter: 'blur(12px)', borderBottom: '1px solid #16263a' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 9, minWidth: 0 }}>
        <img src={LOGO} alt="" width="34" height="34" style={{ width: 34, height: 34, borderRadius: 10, flex: 'none',
          boxShadow: '0 0 14px -3px rgba(52,211,160,0.55)' }} />
        <strong style={{ fontSize: 16, letterSpacing: '0.01em', whiteSpace: 'nowrap', color: '#f3f6fb' }}>SuperBot{' '}
          <span style={{ color: '#f5c451' }}>EVX</span></strong>
        <span style={{ fontSize: 12, fontWeight: 800, padding: '2px 9px', borderRadius: 999, whiteSpace: 'nowrap', overflow: 'hidden',
          textOverflow: 'ellipsis', minWidth: 0,
          color: isLive ? '#fecaca' : '#a7f3d0', background: isLive ? '#7f1d1d' : 'rgba(16,185,129,0.16)',
          border: `1px solid ${isLive ? '#b91c1c' : 'rgba(52,211,160,0.45)'}` }}>
          {isLive ? 'LIVE' : 'PAPER'}<span className="evx-wide">{isLive ? ' · sola consultazione' : ' · soldi simulati'}</span></span>
      </div>
      <button type="button" aria-label="Menu" aria-expanded={open} aria-controls="app-menu" onClick={() => setOpen(o => !o)}
        style={{ minWidth: 48, minHeight: 44, borderRadius: 12, border: '1px solid #1e2e44', background: '#0e1828',
          color: '#f3f6fb', cursor: 'pointer', display: 'flex', alignItems: 'center', justifyContent: 'center', flex: 'none' }}>
        <Menu size={22} strokeWidth={2} aria-hidden="true" /></button>
    </div>
    {open && <div role="presentation" onClick={() => setOpen(false)} style={{ position: 'fixed', inset: 0, zIndex: 200,
      background: 'rgba(0,0,0,0.55)' }}>
      <div id="app-menu" role="dialog" aria-modal="true" aria-label="Menu" onClick={e => e.stopPropagation()}
        style={{ position: 'absolute', top: 0, right: 0, width: 'min(320px, 86vw)', height: '100%',
          background: 'linear-gradient(180deg, #0e1828 0%, #070e1a 100%)', borderLeft: '1px solid #1e2e44', overflowY: 'auto',
          boxShadow: '-20px 0 40px -20px rgba(0,0,0,0.8)', paddingTop: 'env(safe-area-inset-top)' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, padding: '16px', fontSize: 13, color: '#9db0c6',
          borderBottom: '1px solid #1e2e44' }}>
          <img src={LOGO} alt="" width="28" height="28" style={{ width: 28, height: 28, borderRadius: 8 }} />
          Impostazioni e strumenti tecnici</div>
        <button type="button" style={item} onClick={() => go('/settings')}><span style={ico}><Settings {...MENU_ICON} /></span>Impostazioni</button>
        <button type="button" style={item} onClick={() => go('/supervisor')}><span style={ico}><Radar {...MENU_ICON} /></span>Agenti e supervisione</button>
        <a href={EVX_URL} target="_blank" rel="noopener noreferrer" style={{ ...item, textDecoration: 'none' }}
          onClick={() => setOpen(false)}><span style={ico}><Bot {...MENU_ICON} /></span>
          <span>Evolution X<span style={{ display: 'block', fontSize: 12, color: '#9db0c6' }}>
            Rete privata Tailscale · serve il connettore Termux attivo</span></span></a>
        <button type="button" style={item} onClick={switchMode}><span style={{ ...ico, color: isLive ? '#cdd6e3' : '#f87171' }}>
          <CircleDot {...MENU_ICON} /></span>
          {isLive ? 'Torna alla modalità PAPER' : 'Modalità LIVE (sola consultazione)'}</button>
        <button type="button" style={item} onClick={() => { setOpen(false); onLogout(); }}><span style={ico}><LogOut {...MENU_ICON} /></span>Esci</button>
        <button type="button" style={{ ...item, color: '#9db0c6', fontSize: 14, borderBottom: 'none' }} onClick={() => setOpen(false)}>
          <span style={{ ...ico, color: '#9db0c6' }}><X {...MENU_ICON} /></span>Chiudi il menu</button>
      </div>
    </div>}
  </>;
}
