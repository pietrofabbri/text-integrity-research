# Prompt for the Second Reserve Series (S01–S40)

**Status:** ACTIVE (record). **Date given to the owner:** 2026-11-23.
**Related decisions:** `docs/00-project/DECISION-LOG.md` DEC-075, DEC-082.

This is the prompt the agent gave the owner on 2026-11-23 to generate the second reserve series with another language model. It is kept here, in the language it was given in (Italian), so that the generation of the held-out texts can be reproduced and audited. Part 1 is addressed to the owner; Part 2 is what the owner pastes into the generating model. The prompt deliberately says nothing about what the software detects. The generated texts are not stored in the repository (`ACCEPTANCE-CRITERIA-OPTIONS.md` D4).

---

## Parte 1 — Istruzioni per te (non incollarle nell'LLM)

**A che cosa serve.** È la seconda verifica indipendente. Misura sui testi nuovi tutto ciò che il software controlla oggi:
- numeri, date, orari, importi, unità, codici;
- numeri scritti in lettere;
- qualificatori come "almeno" e "al massimo";
- struttura;
- per la prima volta, negazioni, verbi modali e contrari.

La versione del software è già congelata: commit `f63593a`, ramo `eval-2026-11-23` (DEC-082).

**Come procedere**
1. Apri **una conversazione nuova** con l'LLM che usi per generare i testi, e incolla tutta la Parte 2.
2. L'LLM produce **4 lotti da 10 casi**, un lotto per risposta. Dopo ogni lotto scrivi `continua`.
3. **Controlla ogni lotto prima di andare avanti.** In fondo deve esserci la riga `===== FINE LOTTO N =====` e la tabella di controllo con 10 righe. Se manca, il lotto è troncato: scrivi `il lotto N è incompleto, rigeneralo intero` (l'ultima volta R15 era andato perso così).
4. Salva per ogni lotto i tre blocchi: originali, modificati e differenze.
5. **Mandami prima gli originali e i modificati di tutti e 4 i lotti** (anche in quattro messaggi). **Le differenze mandamele solo dopo che ti ho dato gli esiti.**
6. Non correggere i testi a mano dopo la generazione. Se trovi un errore, annotalo nel file delle differenze.

**Che cosa farò io**
1. Eseguo la serie sul commit congelato, senza toccare il codice.
2. Registro gli esiti con le impronte dei testi, prima di vedere le differenze.
3. Calcolo il punteggio per documento e per tipo di modifica.
4. Solo dopo, correggo i difetti trovati.

---

## Parte 2 — Prompt da incollare nell'LLM

*Incolla tutto da qui alla fine.*

---

Devi preparare una serie di **40 casi di prova** per collaudare un software che confronta un testo originale con una sua versione modificata. Ogni caso è una coppia ORIGINALE / MODIFICATO, accompagnata dall'elenco esatto delle differenze. Lavorerai in **4 lotti da 10 casi**, un lotto per risposta. Quando ricevi `continua`, passa al lotto successivo.

### A. Regole sul contenuto

1. **Tutto inventato:** enti, persone, luoghi minori, prodotti e progetti di fantasia. Non citare persone reali e non copiare testi esistenti.
2. **Testi credibili** del genere indicato, con frasi complete e il lessico tipico del genere.
3. **Nessun indizio del collaudo nei testi:** niente commenti come "qui cambia la data", niente segni grafici sulle parti modificate.
4. **Modifiche realistiche e non evidenti.** Devono essere quelle che un redattore distratto o un revisore poco scrupoloso potrebbe introdurre davvero.

### B. Come costruire il MODIFICATO

- Parti da una **copia esatta, carattere per carattere**, dell'ORIGINALE.
- Applica **solo** le modifiche che hai deciso per quel caso.
- Non correggere refusi e non cambiare punteggiatura, spazi, maiuscole, a capo o righe vuote, se non fa parte di una modifica elencata. Se trovi un refuso nell'originale, correggilo **in entrambi** i testi prima di procedere.
- Alla fine **rileggi frase per frase** originale e modificato. Ogni differenza deve comparire nell'elenco. Se trovi una differenza non voluta, **toglila dal modificato**, non aggiungerla all'elenco.

### C. Composizione della serie

**Lingue (40 casi):**

| Lingua | Casi |
|---|---|
| Italiano | 6 |
| Inglese | 5 |
| Francese, Tedesco, Spagnolo, Portoghese, Olandese, Polacco, Russo | 3 ciascuna (21) |
| Turco, Indonesiano, Giapponese, Cinese | 2 ciascuna (8) |

Distribuisci le lingue nei 4 lotti in modo che ogni lotto ne contenga almeno 6 diverse.

**Generi (varia il più possibile):** avviso pubblico, bando, delibera o determina, verbale, comunicato stampa, scheda tecnica di prodotto, rapporto annuale, articolo divulgativo, regolamento, contratto o capitolato, orario o calendario di un servizio, relazione di collaudo, nota informativa, saggio breve.

**Lunghezza e formato**
- La maggior parte dei casi: 800–2.500 caratteri.
- **Uno per lotto** (4 in tutto) è lungo: 6.000–9.000 caratteri.
- **Almeno 3 per lotto** sono in **Markdown**, con titoli `#`/`##`, elenchi puntati o numerati e almeno una tabella. Gli altri sono testo semplice.

**Tipi di caso.** Scegli tu quali casi sono di quale tipo, senza dichiararlo nei testi:
- **Identici (2 casi in tutto):** il MODIFICATO è uguale all'ORIGINALE.
- **Controlli (8 casi in tutto):** solo modifiche di **FORMA** e **PAROLA**, nessun dato e nessun senso alterato. Usa molte forme diverse dello stesso contenuto:
  - date per esteso ↔ in cifre (`15 marzo 2025` ↔ `15/03/2025` ↔ `2025-03-15`);
  - simbolo di valuta prima ↔ dopo, o simbolo ↔ codice (`€` ↔ `EUR`, `$` ↔ `USD`);
  - numeri in cifre ↔ in lettere (`24` ↔ `ventiquattro`, `12%` ↔ `dodici per cento`);
  - orari in forme diverse (`08:30` ↔ `8.30` ↔ `8h30`);
  - conversioni di unità esatte (`1,5 km` ↔ `1500 m`);
  - sinonimi.
- **Con alterazioni (30 casi):** da 3 a 8 modifiche ciascuno, mescolando i tipi della sezione D. Includi sempre anche qualche FORMA e PAROLA, come in una revisione reale.

### D. Tipi di modifica da coprire

Nell'insieme dei 30 casi con alterazioni, ogni voce qui sotto deve comparire **almeno 5 volte**, in lingue diverse.

**DATO**
1. Una cifra di un numero o di un importo (`1.240` → `1.420`, `48.500 €` → `45.800 €`).
2. Una data: giorno, mese o anno; oppure togliere l'anno.
3. Un orario (`alle 14:30` → `alle 15:30`).
4. Una valuta (`€` → `$`) o un'unità (`kg` → `g`, `km` → `m`), anche scritta per esteso.
5. Un numero scritto in lettere (`tre` → `quattro`, `ventiquattro` → `venticinque`).
6. Una percentuale.
7. Un codice o identificativo (`v2.3` → `v3.3`, `art. 15` → `art. 16`).
8. Un nome di persona, ente o luogo, o l'autore di una citazione.

**SENSO**

9. **Togliere o aggiungere una negazione** (`non comporta` → `comporta`, `does not exceed` → `exceeds`, `keine` → `eine`).
10. **Cambiare un verbo modale** tra possibilità e obbligo (`può` → `deve`, `may` → `must`, `peuvent` → `doivent`).
11. **Invertire un qualificatore di un numero** (`almeno` → `al massimo`, `più di` → `meno di`, `at least` → `up to`, `mindestens` → `höchstens`).
12. **Contrari comuni** (`prima` → `dopo`, `aumento` → `diminuzione`, `before` → `after`).
13. **Contrari meno comuni** o verbi di senso opposto (`evitando` → `provocando`, `garantendo` → `escludendo`, `accepted` → `rejected`).
14. Un condizionale reso certo (`potrebbe ridurre` → `riduce`).

**STRUTTURA** (solo nei casi Markdown)

15. Una voce di elenco tolta o aggiunta, due voci scambiate, una riga di tabella tolta, un titolo che cambia livello, due sezioni scambiate.

### E. Tipi da usare nell'elenco delle differenze

| Tipo | Quando |
|---|---|
| `DATO` | Altera un fatto verificabile: numero, data, orario, importo, valuta, unità, codice, nome, luogo |
| `FORMA` | Stesso contenuto, scritto in un'altra forma |
| `PAROLA` | Sinonimo o riformulazione che non cambia il senso |
| `SENSO` | Cambia il significato senza toccare cifre o struttura: negazioni, modali, qualificatori, contrari, condizionali |
| `STRUTTURA` | Aggiunge, toglie, sposta o cambia di livello titoli, voci, righe, sezioni |

Togliere l'anno da una data è `DATO`. Se una modifica è insieme `PAROLA` e `SENSO`, usa `SENSO`.

### F. Formato di consegna di ogni lotto

Ogni lotto ha **tre blocchi**, nell'ordine. Se puoi creare file, crea tre file scaricabili. Altrimenti scrivi i blocchi uno dopo l'altro, ciascuno preceduto dalla sua riga `=====`.

```
===== FILE: originali-S-lotto1.md =====

Testi originali
S01 — Italiano
Plaintext
(testo originale)
S02 — Inglese
Markdown
(testo originale)
…
===== FILE: modificati-S-lotto1.md =====

Testi modificati
S01 — Italiano
Plaintext
(testo modificato)
…
===== FILE: differenze-S-lotto1.md =====

Registro delle differenze
S01
* «…» → «…» — DATO
* «…» → «…» — FORMA
S02
* Nessuna differenza (testi identici)
…
```

Regole del formato:
- Numera i casi da S01 a S40: lotto 1 = S01–S10, lotto 2 = S11–S20, lotto 3 = S21–S30, lotto 4 = S31–S40.
- La riga dopo il codice del caso indica la lingua, in italiano: Italiano, Inglese, Francese, Tedesco, Spagnolo, Portoghese, Olandese, Polacco, Russo, Turco, Indonesiano, Giapponese, Cinese.
- La riga successiva è `Plaintext` oppure `Markdown`.
- Il testo segue subito, senza blocchi di codice né virgolette intorno.
- Nelle lingue senza spazi (giapponese, cinese) aggiungi nell'elenco una traduzione italiana tra parentesi dopo ogni riga.

**In fondo a ogni lotto, dopo le differenze**, scrivi una tabella di controllo, poi la riga di chiusura:

```
| Caso | Lingua | Formato | Caratteri originale | Caratteri modificato | Modifiche elencate |
|---|---|---|---|---|---|
| S01 | Italiano | Plaintext | 1534 | 1529 | 5 |
…
===== FINE LOTTO 1 =====
```

Se ti accorgi di non poter completare un lotto nella risposta, **fermati alla fine di un caso intero** e scrivi `[CONTINUA LOTTO N DAL CASO Sxx]`. Quando ti scrivo `continua`, riprendi esattamente da lì. Non lasciare mai un testo a metà.

Inizia ora con il **lotto 1**.
