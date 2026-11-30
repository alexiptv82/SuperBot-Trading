import React from 'react';
import { useNavigate } from 'react-router-dom';
import { EVX_URL } from '../components/NavBar';
import ModalitaEsecuzione from '../components/ModalitaEsecuzione';
import { C, Card, Note, Page, PageHeader, Pill, Section } from '../paperApp/kit';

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

const BTN = { display: 'block', textAlign: 'center', textDecoration: 'none', fontWeight: 800, fontSize: 17, color: '#04130e',
  background: '#5eead4', borderRadius: 14, padding: '15px 12px', minHeight: 52, boxSizing: 'border-box' };
const BTN2 = { display: 'block', width: '100%', textAlign: 'left', font: 'inherit', fontSize: 14, color: C.text, cursor: 'pointer',
  background: C.card, border: `1px solid ${C.line}`, borderRadius: 12, padding: '12px 14px', marginBottom: 8, minHeight: 48 };

export default function EvolutionX() {
  const nav = useNavigate();
  return <Page>
    <PageHeader title="Evolution X Fusion" subtitle="Bot operativo · solo PAPER · capitale virtuale 2.000 USDT · 27 strumenti">
      <div style={{ marginTop: 8, display: 'flex', gap: 6, flexWrap: 'wrap' }}>
        <Pill color="#5eead4">PAPER</Pill><Pill>nessun denaro reale</Pill><Pill>rete privata Tailscale</Pill>
      </div>
    </PageHeader>
    <Section title="Modalità di esecuzione">
      <ModalitaEsecuzione />
    </Section>
    <Card accent="#5eead4">
      <a href={EVX_URL} target="_blank" rel="noopener noreferrer" style={BTN} data-testid="apri-evx">Apri Evolution X</a>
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
      <button type="button" style={BTN2} onClick={() => nav('/brain-unico')}>🧠 Brain precedente (Falco Evoluto, Brain Scalp)</button>
      <button type="button" style={BTN2} onClick={() => nav('/trades')}>💹 Trade dei bot precedenti</button>
      <button type="button" style={BTN2} onClick={() => nav('/performance')}>📈 Performance dei bot precedenti</button>
      <button type="button" style={BTN2} onClick={() => nav('/archivio')}>🗄️ Archivio completo (Falco, Toro, Arena, RC1)</button>
    </Section>
  </Page>;
}
