# 30/11/2026 17:00 Europe/Rome (16:00 UTC) — Restyling grafico SuperBot EVX: pronto, non pubblicato

Autore: Claude Code, su richiesta del proprietario (solo grafica, mentre si attende il collaudo PAPER).

**Cosa non è stato toccato:**
- motore, strategie, capitale, journal, memoria;
- connettore, pairing, autenticazione, API e chiusure.

**Cosa non è stato fatto:** nessun deploy, merge o riavvio; nessuna modifica alla VPS; nessuna chiamata alle API del
bot.

Alle 15:59 UTC EVX risultava invariato: pausa, PAPER, budget AI False, 0 posizioni, 8/8 servizi.

## App SuperBot EVX (PWA)
**Ramo** `claude/evx-restyling-20261130`, commit `7e886647`.
- Parte dal ramo delle modalità di esecuzione (`2ed51658`, non pubblicato), che a sua volta parte da `b73bb1d8`, la
  versione online. La pubblicazione porterebbe quindi anche la sezione «Modalità di esecuzione», di sola
  visualizzazione.
- Ramo **locale**, non pushato.

**Logo e icone:**
- il logo fornito dal proprietario è il logo ufficiale (`public/brand/superbot-evx-logo.webp`, 51 KB);
- icone 192 e 512 «any»;
- icona maskable 512 con il logo al 75 %, sopra il fondo del logo: robot e scritte restano dentro il cerchio di
  sicurezza, verificato con le maschere a cerchio e a squircle di One UI;
- apple-touch 180 e favicon (il robot).

**Manifest:** nome e nome breve «SuperBot EVX», colori `#050a14`. **Identità invariata:** `start_url` e `scope` restano
«/» e non c'è nessun `id` nuovo, quindi niente seconda installazione.

**Service worker:** cache `v4` (logo e icone nuove), regole invariate: API mai in cache, pagine «network-first».

**Schermata iniziale:** in `index.html`. Logo con alone verde e oro, visibile solo finché React non disegna l'app:
nessuna attesa aggiunta; con «riduci animazioni» resta ferma.

**Stile:**
- blu notte, schede sfumate con una leggera luce smeraldo;
- marchio smeraldo e oro;
- profitti (verde chiaro), perdite (rosso), avvisi (ambra) e accento (turchese) restano distinti;
- icone vettoriali lucide (già tra le dipendenze) per barra, menu ed Evolution X;
- marchio con logo nella barra superiore; pagina di accesso e pagina Evolution X rinnovate;
- sui telefoni (fino a 460 px) la barra mostra solo «PAPER» o «LIVE».

**Pagine:**
- Brain, Trade, Risultati e Archivio cambiano tramite il kit condiviso;
- le pagine tecniche e storiche più vecchie (classici, LIVE, impostazioni) prendono solo il nuovo fondo.

Nessuna funzione o schermata rimossa.

**Prove:**
- Jest 219/219 (aggiornate solo le due attese sulle icone: le etichette restano identiche);
- build pulita dal commit;
- prova mobile reale (Chromium, 360, 412 e 840 px, Fold aperto) **108/108**: niente scorrimento orizzontale, nessun
  testo sotto 12 px, immagini caricate, nessun errore JS, solo letture API, manifest con identità invariata.

## Pubblicazione preparata (NON eseguita)
**Pacchetto:** `rilascio/web-evx-restyling-7e886647`:
- `ui/SHA256SUMS` `3fcd8bea…`;
- pacchetto `35b748b4…`;
- comando in `rilascio/web-evx-restyling-7e886647.COMANDO-TERMIUS.txt`.

**Perché lo script r3.** Lo script attuale `70-interfaccia.sh` **conserva** manifest, service worker e icone del sito:
con quello, nome e icona nuovi non arriverebbero mai al telefono. La r3 aggiunge l'opzione esplicita `--pwa-brand`:
- usa manifest, service worker e icone della candidata;
- solo se `start_url`, `scope`, `display` e `id` coincidono con quelli online;
- solo se il service worker mantiene «API mai in cache».

Senza l'opzione tutto resta come prima. Il rollback riporta l'intera versione precedente.

**Test dello script:** 121/121, di cui 15 nuovi:
- 6 rifiuti senza modifiche;
- pubblicazione con le icone nuove;
- rollback;
- solo letture di systemctl.

Mutazioni sulle nuove protezioni: 8/8. Il primo giro era falso, perché la candidata era un collegamento simbolico; è
stato rifatto su copie vere, e la copia non mutata passa 121/121.

**Sul telefono, dopo la pubblicazione:**
1. si apre la stessa app: niente disinstallazione, dati e accesso conservati;
2. alla seconda apertura prende il controllo il nuovo service worker;
3. nome e icona del launcher li aggiorna Chrome da solo, di solito entro 24 ore. **Non reinstallare.**

## Dashboard Evolution X (quella aperta dal connettore)
**Ramo EVX** `evx/restyling-dashboard-20261130`, commit `a292d79` (su `5aba2ed`), nella copia
`rilascio/evolution-x/evx-l0`.

- **Solo il foglio di stile** di `evx_dashboard_page.py`. HTML, testi, dati, chiusure e chiave sono invariati, come la
  **CSP `default-src 'none'`**: il marchio «EVX» è disegnato in CSS, senza immagini.
- **Prove:** test della dashboard 80 superati e 4 saltati, come prima; schermate prima e dopo a 360, 412 e 840 px,
  nessuna violazione della CSP.
- **Non installata:** richiede un rilascio EVX (stage nuovo, riavvio della dashboard), da fare **dopo** il collaudo
  PAPER di 48 ore.

## Da decidere (proprietario)
1. Autorizzare la pubblicazione dell'app, comando pronto. Si può fare anche durante il collaudo: tocca solo file
   statici, nessun servizio EVX.
2. La dashboard EVX insieme al prossimo rilascio EVX, dopo il collaudo.
