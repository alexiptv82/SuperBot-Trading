# 30/11/2026 09:32 Europe/Rome (08:32 UTC) — Interfaccia SuperBot con Evolution X principale pubblicata

Autore: Claude Code. Verifica in sola lettura dalla VPS.

- Il proprietario ha eseguito il comando della sola interfaccia (pacchetto `web-evx-principale-b73bb1d8-r2`): `UI_EXIT_CODE=0`.
- Verifica di Claude Code alle 08:30 UTC:
  - il sito risponde 200 e il suo index (`ded810e4…`) coincide sia con la build installata sia con la candidata;
  - il bundle online contiene la sezione Evolution X (`main.3564204a.js`);
  - manifest e service worker rispondono 200, quindi la PWA è la stessa e non va reinstallata;
  - il backend dell'app risponde 200/401; il backup di ritorno `.brain-unico-webui-previous` è presente;
  - runner, uscite, ponte chiusure e dashboard EVX sono attivi.
- Lo ZIP del connettore V2.1 è stato reinviato al proprietario, identico all'originale collaudato (sha256 `ef77c375…`,
  12 file uguali ai sorgenti provati). Nessuna ricostruzione, nessuna modifica del codice.
- EVX su stage 19e4, in pausa, PAPER, budget AI zero.
- Prossimo passo: installazione in Termux, avvio automatico, riavvio, poi impronta e chiave pubblica → procedura C.
