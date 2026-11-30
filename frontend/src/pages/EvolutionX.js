import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Archive, Brain, CandlestickChart, ChevronRight, ExternalLink, TrendingUp } from 'lucide-react';
import { EVX_URL } from '../components/NavBar';
import ModalitaEsecuzione from '../components/ModalitaEsecuzione';
import { BRAND_GRADIENT, C, Card, GLOW, Note, Page, Pill, SURFACE, Section } from '../paperApp/kit';

// Evolution X Fusion: il bot operativo (solo PAPER) e la sezione principale dell'app. I suoi dati NON passano da
// questo sito: la dashboard resta nella rete privata Tailscale e il telefono la apre tramite il connettore locale
// (Termux, 127.0.0.1:8765), che verifica TLS sul nome originale e richiede il browser abbinato.
// Falco, Toro e il Brain precedente sono dismessi dal 29/11/2026: restano consultabili come storico.
export const EVX_CONTENUTI = [
  'Capitale contabilizzato, equity e profitti/perdite (realizzati e del giorno UTC)',
  'Posizioni aperte, valorizzazione e slot disponibili (10)',
  'Storico delle chiusure e salvadanaio',
  'Stato operativo dei servizi e del servizio indipendente delle uscite',
  'Consumo AI: costi, modelli e budget autorizzato',
  'Signal Lab, Forecast, Fusion, Ghost Trading, memoria e Router',
  'Chiusura manuale sicura di una posizione PAPER (con conferma)',
];

// SuperBot EVX (restyling 30/11/2026): solo grafica; testi, collegamenti e navigazione invariati.
const LOGO = `${process.env.PUBLIC_URL || ''}/brand/superbot-evx-logo.webp`;
const BTN = { display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 8, textAlign: 'center', textDecoration: 'none',
  fontWeight: 800, fontSize: 17, color: '#04130e', background: BRAND_GRADIENT, borderRadius: 14, padding: '15px 12px', minHeight: 52,
  boxSizing: 'border-box', boxShadow: '0 10px 26px -12px rgba(16,185,129,0.75), inset 0 1px 0 rgba(255,255,255,0.35)' };
const BTN2 = { display: 'flex', alignItems: 'center', gap: 12, width: '100%', textAlign: 'left', font: 'inherit', fontSize: 14,
  color: C.text, cursor: 'pointer', background: SURFACE, border: `1px solid ${C.line}`, borderRadius: 14, padding: '12px 14px',
  marginBottom: 8, minHeight: 52, boxShadow: GLOW };
const ICO = { display: 'flex', alignItems: 'center', justifyContent: 'center', width: 32, height: 32, borderRadius: 10, flex: 'none',
  background: 'rgba(45,212,191,0.12)', color: C.accent };
const Storico = ({ Icon, children, onClick }) => <button type="button" style={BTN2} onClick={onClick}>
  <span style={ICO}><Icon size={18} strokeWidth={2} aria-hidden="true" /></span>
  <span style={{ flex: 1, minWidth: 0 }}>{children}</span>
  <ChevronRight size={18} strokeWidth={2} aria-hidden="true" style={{ color: C.muted, flex: 'none' }} />
</button>;

export default function EvolutionX() {
  const nav = useNavigate();
  return <Page>
    <header style={{ position: 'relative', overflow: 'hidden', margin: '4px 0 6px', padding: '18px 16px', borderRadius: 22,
      background: 'radial-gradient(90% 80% at 15% 20%, rgba(16,185,129,0.22) 0%, rgba(16,185,129,0) 60%), '
        + 'radial-gradient(60% 60% at 100% 100%, rgba(245,196,81,0.12) 0%, rgba(245,196,81,0) 60%), ' + SURFACE,
      border: `1px solid ${C.line}`, boxShadow: GLOW, display: 'flex', alignItems: 'center', gap: 14 }}>
      <img src={LOGO} alt="SuperBot EVX" width="96" height="96" style={{ width: 96, height: 96, borderRadius: 22, flex: 'none',
        boxShadow: '0 0 30px -6px rgba(52,211,160,0.55), 0 0 0 1px rgba(245,196,81,0.22)' }} />
      <div style={{ minWidth: 0 }}>
        <h1 style={{ fontSize: 24, fontWeight: 800, margin: 0, color: C.text, letterSpacing: '-0.015em', lineHeight: 1.15 }}>
          Evolution X Fusion</h1>
        <div aria-hidden="true" style={{ width: 44, height: 3, borderRadius: 2, background: BRAND_GRADIENT, margin: '6px 0' }} />
        <div style={{ fontSize: 13, color: C.muted, lineHeight: 1.4 }}>Bot operativo · solo PAPER · capitale virtuale 2.000 USDT · 27 strumenti</div>
        <div style={{ marginTop: 8, display: 'flex', gap: 6, flexWrap: 'wrap' }}>
          <Pill color="#34d3a0">PAPER</Pill><Pill>nessun denaro reale</Pill><Pill color={C.gold}>rete privata Tailscale</Pill>
        </div>
      </div>
    </header>
    <Section title="Modalità di esecuzione">
      <ModalitaEsecuzione />
    </Section>
    <Card accent="#34d3a0">
      <a href={EVX_URL} target="_blank" rel="noopener noreferrer" style={BTN} data-testid="apri-evx">Apri Evolution X
        <ExternalLink size={18} strokeWidth={2.4} aria-hidden="true" /></a>
      <Note style={{ marginTop: 10 }}>La dashboard si apre nel browser del telefono tramite il connettore locale, che parte da solo
        all'accensione. I dati di Evolution X non passano da questo sito.</Note>
    </Card>
    <Section title="Cosa trovi nella dashboard">
      <Card><ul style={{ margin: 0, paddingLeft: 18, color: C.text, fontSize: 14, lineHeight: 1.6 }}>
        {EVX_CONTENUTI.map(t => <li key={t}>{t}</li>)}</ul></Card>
    </Section>
    <Section title="Se non si apre">
      <Card><ul style={{ margin: 0, paddingLeft: 18, color: C.muted, fontSize: 13, lineHeight: 1.6 }}>
        <li>«Impossibile raggiungere il sito»: tocca l'icona <b>Evolution X</b> del widget Termux.</li>
        <li>«Browser non abbinato»: stessa icona; riabbina il browser.</li>
        <li>«Evolution X non raggiungibile»: accendi Tailscale (VPN sempre attiva).</li>
      </ul></Card>
    </Section>
    <Section title="Storico dei bot precedenti" hint="Falco, Toro e il Brain precedente sono dismessi dal 29/11/2026: dati conservati, sola consultazione, nessuna attività.">
      <Storico Icon={Brain} onClick={() => nav('/brain-unico')}>Brain precedente (Falco Evoluto, Brain Scalp)</Storico>
      <Storico Icon={CandlestickChart} onClick={() => nav('/trades')}>Trade dei bot precedenti</Storico>
      <Storico Icon={TrendingUp} onClick={() => nav('/performance')}>Performance dei bot precedenti</Storico>
      <Storico Icon={Archive} onClick={() => nav('/archivio')}>Archivio completo (Falco, Toro, Arena, RC1)</Storico>
    </Section>
  </Page>;
}
