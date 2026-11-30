import React from 'react';
import { C, Note } from '../paperApp/kit';

// Le tre modalita' di esecuzione di Evolution X Fusion (un solo motore intelligente; esecuzione, credenziali, portafogli e
// contabilita' separati). Questa e' solo VISUALIZZAZIONE: l'app non ha alcun comando per cambiare modalita'. Il passaggio
// a DEMO o LIVE si fa sulla VPS, con autorizzazione esplicita del proprietario; LIVE oggi non e' attivabile in nessun modo.
export const MODALITA_ATTIVA = 'paper';
export const LIVE_ATTIVABILE = false;
export const MODALITA = [
  { id: 'paper', label: 'PAPER', colore: '#5eead4', stato: 'attiva',
    testo: 'Simulazione interna, capitale virtuale 2.000 USDT. Nessun ordine verso Bitget.' },
  { id: 'demo', label: 'DEMO Bitget', colore: '#fbbf24', stato: 'in preparazione',
    testo: 'Ordini veri sul Demo Trading di Bitget, con fondi simulati e una chiave Demo dedicata.' },
  { id: 'live', label: 'LIVE Bitget', colore: '#f87171', stato: 'non attivabile',
    testo: 'Denaro reale su un sub-account dedicato solo a Evolution X. Richiede la tua autorizzazione scritta.' },
];

const TILE = { flex: '1 1 0', minWidth: 0, borderRadius: 12, padding: '10px 8px', boxSizing: 'border-box', minHeight: 64 };

export default function ModalitaEsecuzione({ attiva = MODALITA_ATTIVA }) {
  const corrente = MODALITA.some(m => m.id === attiva) ? attiva : 'paper';
  return <div data-testid="modalita-esecuzione">
    <div role="list" aria-label="Modalità di esecuzione" style={{ display: 'flex', gap: 6 }}>
      {MODALITA.map(m => {
        const on = m.id === corrente;
        return <div key={m.id} role="listitem" data-testid={`modalita-${m.id}`} aria-current={on ? 'true' : undefined}
          aria-disabled={on ? undefined : 'true'}
          style={{ ...TILE, border: `${on ? 2 : 1}px solid ${on ? m.colore : C.line}`, background: on ? C.card : 'transparent',
            opacity: on ? 1 : 0.78 }}>
          <div style={{ fontWeight: 800, fontSize: 14, color: on ? m.colore : C.text }}>{m.label}</div>
          <div style={{ fontSize: 12, color: C.muted, marginTop: 2 }}>{on ? '● attiva' : (m.id === 'live' ? '🔒 ' : '') + m.stato}</div>
        </div>;
      })}
    </div>
    <Note style={{ marginTop: 8 }}>{MODALITA.find(m => m.id === corrente).testo} Capitale, ordini e contabilità di ogni
      modalità restano separati e non si sommano mai. Dall'app non si può cambiare modalità.</Note>
  </div>;
}
