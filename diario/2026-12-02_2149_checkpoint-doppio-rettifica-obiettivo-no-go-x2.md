# Checkpoint verificabile SuperBot-Trading — 02/12/2026 21:49 Europe/Rome

> Novità consolidata: il proprietario rettifica esplicitamente che coprire il costo dell'abbonamento Claude Max non è un obiettivo di trading. L'obiettivo è migliorare e valorizzare il bot massimizzando il rendimento netto sostenibile per unità di rischio. La revisione documentata del Blocco 1 X2 mantiene il NO-GO all'installazione e identifica difetti di validazione da correggere prima di ML, aumento rischio o uso dell'holdout.

## Perimetro e fonti

- Solo documentazione; trading esclusivamente PAPER. Nessuna modifica a codice operativo, VPS, servizi, strategie, ordini, GitHub Actions, merge, deploy, reboot, reset o API a pagamento.
- Consultati GitHub `alexiptv82/SuperBot-Trading` ramo `diario`, `STATO.md`, ramo X2, PR RC84 #80, extbackup e specifica X2; Library `ULTIMO-STATO-SUPERBOT.md` v189; checkpoint Evolution X delle 21:19; conversazioni recenti effettivamente accessibili.
- Nessuna verifica live indipendente della VPS e nessuna trascrizione integrale di chat eliminate. Nessun segreto letto o pubblicato.

## Stato consolidato

- **Obiettivo:** Evolution X come laboratorio PAPER unificato con memoria, adattamento ai regimi, rischio/profitti, rollback e validazione riproducibile; preservare storici, contabilità ed EventJournal.
- **Portafogli storici:** Falco/Hawk 1.000 USDT/10 slot; Toro/Bull 1.000/3; Brain 2.000/10. Falco/Toro: 93 golden, 91 SHORT, +1.861 USDT, +0,59 R, IC 95% [+0,31;+0,88]; dopo il 16/10, 251 SHORT a −0,23 R. Brain/V2: 320 decisioni, spesa 0,94602 USD, equity 1.913,94, zero posizioni secondo rapporto; APT circa −86 USD/−1 R.
- **V3 PAPER:** stage dichiarato `b94a01eb9ee2e8c8`, sorgente `a136309796b47a86241a2bb71ca46dfccd9f03b9`, finestra fino al 04/12 13:04:52 UTC. PEPE chiusa −19,73; BTC SHORT/HYPE LONG erano riferite aperte ma non riconfermate. Tre aperture con `claude_missing_v3_half_risk`; E8 recuperato dopo circa due minuti, causa ignota.
- **V3 implementata secondo fonte:** 27 mercati/15 min, max 6 candidati DeepSeek/giro, timeout 90 s; continuation/breakout/laterale/contrarian; stop 1,2 ATR oltre struttura e non sotto costi, target 1,8–2 R, parziale 35% a 1 R, BE a 1 R, trailing da 1,5 R/0,8 R; rischio 4,3%/posizione, 12% aggregato, 10 slot; Ghost per setup, Forecast consultivi e radar parziale.
- **Universo desiderato:** escludere meme coin e ridurre a circa dieci strumenti solo dopo analisi storica e fuori campione. ETH non va esclusa senza dati.
- **Stile desiderato:** bot meno frenato e più offensivo, vicino allo spirito Falco/Toro/primo Brain, ma non iperattivo; non limitarlo a 1–2 piccoli trade/giorno. Niente quota trade obbligatoria, martingala o filtri ridondanti; confrontare profili esclusivamente in PAPER.

## Rettifica dell'obiettivo e budget

- Il costo dell'abbonamento Claude Max **non è un obiettivo di rendimento** e non deve guidare strategia, frequenza, rischio o sviluppo.
- Il riferimento dell'utente al ritorno sull'investimento serviva soltanto a chiarire che un investimento nel progetto deve avere un ritorno più un guadagno, non a fissare una soglia pari al costo Max.
- Obiettivo corretto: trovare una soluzione verificabile che migliori e valorizzi il bot, massimizzando rendimento netto sostenibile rispetto al rischio.
- Circa 100 USD di crediti Max restano una dichiarazione non verificata. Il tetto indicativo di 50 USD per test è separato dal budget V3 3,50 USD e **non è autorizzato**; nessuna spesa nuova è stata eseguita.
- Nessuna AI trader definitiva è scelta: Fable, Opus e DeepSeek restano candidati/proposte da confrontare. L'AI non deve sostituire la prova di edge.

## X2 Blocco 1 e revisione NO-GO

- `SuperBot-Trading/diario` verificato prima di questa scrittura a `c0cb40a190f8155c9a880fda5d0fea1484e14a57`.
- Ramo `claude/x2-select-intelligence-20261202` verificato a `18b7d3d85cb6bbb521d66162570d3bb116655983`; snapshot del Blocco 1 `60f9e7de`. Sorgente locale `8b47412` è dichiarata nel diario Evolution X, non controllata come oggetto remoto qui.
- La fonte Evolution X 21:19 riferisce 25 test PASS, 180 giorni di dati e S7 +0,043 R su 248 candidati, ma S7 non è validato. Questo checkpoint non ha rieseguito i test.
- Risultati sviluppo dichiarati: X2 adattivo −895 USDT; profilo fisso 1,5% −587, 2,5% −785, 4,3% −1.275 senza floor. Il rischio più alto peggiora la perdita in assenza di edge.
- NO-GO all'installazione per rilievi documentati e non riesaminati qui: look-ahead nel fill, holdout non sigillato e senza prova di mancata consultazione umana, drawdown non relativo al picco, assenza di mark-to-market e cap sul margine aggregato, funding incompleto.
- Il replay negativo precedente resta valido come segnale di stop: S1–S6 tra −0,06 e −0,14 R/trade; S7 positivo ma non significativo/validato; nessun vantaggio dimostrato.
- Accesso al repository privato Evolution-X ancora mancante secondo diario. Stato VPS, E8 e Claude V3 non riconfermato.

## Branch, PR, backup e chiavi

- Specifica X2 originaria: `claude/evx-collaudo-riparti-20261201` @ `3c7e1678fa0ca992f9df07e53dac50bbd9f5e294`; diario specifica @ `e4860ecdfb926ad854aada2a579c6b6662d10f38`.
- RC84 PR #80: open, draft, non merged; head `0e29a73a36f668643da4088178bacb8616a45ac0`, base `1e64684b9d813aad1ca1c7d344872333e451fd05`. Nessun test RC84 rieseguito qui.
- Backup esterno: `work/extbackup-bot-stopped-20261109` @ `3dc2116a08058f57fc14b695431f6e3fa1a1ca45`, preparato/testato offline ma non installato.
- Copia cifrata age sul PC: output PowerShell esatto `ESITO: VERIFICA OK`; chiave pubblica derivata coincidente. Prova solo la copia locale PC, non backup VPS/off-host o restore end-to-end.

## Eseguito, preparato, non approvato

- **Eseguito/documentato:** Blocco 1 X2 su ramo separato; replay e test dichiarati; rettifica dell'obiettivo; revisione NO-GO registrata nel diario Evolution X.
- **Preparato:** motore X2 di laboratorio e correzione Telegram non installata.
- **Da correggere prima di procedere:** replay causale, separazione/sigillo holdout con purge, drawdown dal picco, MTM, margine aggregato, funding; poi ripetere baseline e validare S7.
- **Non provato:** edge fuori campione, integrazione runner, stato live VPS/V3/posizioni/Claude/E8, crediti Max, dashboard e budget applicato.
- **Non approvato:** installazione X2, modifica V3, risorse a pagamento/tetto 50 USD, ML o aumento rischio prima della baseline corretta, LIVE, merge RC84, deploy/Actions, reboot/reset, extbackup, ordini reali.

## Blocker, roadmap e ripresa

1. Correggere il simulatore e ripetere il confronto baseline; non usare l'holdout finale prima di aver sigillato processo e purge.
2. Validare S7 fuori campione e con costi/funding completi; nessun aumento rischio senza edge stabile.
3. Decidere ruolo AI e budget con approvazione separata; l'abbonamento Max non è una metrica di successo del bot.
4. Ottenere accesso al repository Evolution-X e mantenere V3 PAPER invariata fino a prove riproducibili.
5. Alla ripresa leggere `STATO.md`, questo checkpoint, quello delle 19:45 e il checkpoint Evolution X 21:19; verificare nuovamente tutti gli SHA e distinguere test dichiarati, rieseguiti e non eseguiti.

