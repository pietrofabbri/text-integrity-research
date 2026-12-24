# Un testo modificato conserva i suoi dati? Valutazione breve

**Stato:** BOZZA, non pubblicata. Se e dove pubblicarla lo decide il proprietario del progetto.
**Versione:** 0.1
**Data:** 24 dicembre 2026
**Fonte:** solo risultati già presenti in questa repo. È la versione semplice di `SHORT-EVALUATION-DRAFT.md`. Se i due testi non coincidono, vale quello inglese.

---

# 1. In breve

Quando si riscrive un testo, un numero o una data possono cambiare senza che nessuno se ne accorga. Può succedere a una persona e può succedere a un'intelligenza artificiale.

Questo strumento confronta due testi, l'originale e la versione modificata. Poi segnala i cambiamenti di questo tipo.

Lo abbiamo provato su 14 documenti che non aveva mai visto. In 11 era stato cambiato un dato: lo strumento li ha segnalati tutti e 11. Negli altri 3 nessun dato era cambiato, ma lo strumento ne ha segnalato uno per errore.

**Sono pochi documenti.** Il risultato vale per questa prova, non per tutti i testi. Lo strumento è ancora sperimentale.

# 2. Che cosa controlla

- **I numeri:** cifre, date, orari, somme di denaro, unità di misura. Controlla anche parole come "circa" o "almeno" davanti a un numero.
- **La struttura:** titoli, elenchi, tabelle, ordine delle parti.
- **Le negazioni e gli obblighi:** parole come "non", "può", "deve". Questa parte non è ancora stata provata su testi nuovi.
- **Quanto è cambiato il testo:** conta le parole cambiate, senza dare un giudizio.

Lo strumento lavora sul computer, senza inviare i testi a nessuno. Con gli stessi testi dà sempre la stessa risposta.

Se dice che va bene, vuol dire: "non ho trovato cambiamenti tra quelli che so cercare". Non vuol dire: "il testo è giusto".

# 3. Come lo abbiamo provato

1. Abbiamo bloccato una versione dello strumento, per non poterla più cambiare.
2. Un'altra intelligenza artificiale ha scritto i testi, le versioni modificate e l'elenco delle modifiche.
3. Lo strumento ha dato le risposte. Le abbiamo registrate **prima** di vedere l'elenco.
4. Solo dopo abbiamo confrontato le risposte con l'elenco.

I casi previsti erano 15. Uno è stato escluso, perché mancava il testo modificato. Un altro era arrivato tagliato alla fine: la parte mancante non è stata contata.

I documenti erano in nove lingue: cinque in italiano, due in inglese e uno per ciascuna delle altre sette.

# 4. I risultati

| Domanda | Risultato | Quanto può variare |
|---|---|---|
| Quanti documenti con un dato cambiato ha segnalato? | 11 su 11 | tra 71,5% e 100% |
| Quanti documenti senza dati cambiati ha segnalato per errore? | 1 su 3 | tra 0,8% e 90,6% |

**Che cosa vuol dire l'ultima colonna?** Con così pochi documenti il valore vero può essere diverso da quello visto. La colonna dice tra quali valori può stare, con un metodo che sbaglia al massimo 5 volte su 100.

Quindi 11 su 11 non vuol dire "non sbaglia mai". Con questi dati non si può escludere che gli sfugga più di un documento su quattro. Sui falsi allarmi sappiamo ancora molto poco: i documenti erano tre, e uno era una copia identica dell'originale, cioè un caso facile.

Guardiamo anche le singole modifiche:

- **Cifre, date e somme:** 24 cambiate, 24 trovate.
- **Parole come "almeno":** 8 cambiate, 7 trovate. Ne è sfuggita una, in olandese.
- **Modifiche solo di forma,** per esempio "24" al posto di "ventiquattro": 22 in tutto. In 18 casi lo strumento ha capito che il dato era lo stesso. In 4 ha dato un falso allarme, sempre nello stesso documento.

Altre 12 modifiche erano di un tipo che la versione provata non doveva controllare, per esempio un nome cambiato. Non le abbiamo contate come errori.

**Dopo la prova abbiamo corretto gli errori trovati.** Per questo la versione di oggi è diversa da quella provata, e **non ha ancora una prova su testi nuovi**. Una seconda prova, con 40 casi, è prevista ma non è stata fatta.

# 5. Che cosa non fa

- **Non capisce il significato.** Se "evitando danni" diventa "provocando danni", non lo segnala come errore.
- **Non controlla i nomi.** Se "Rossi" diventa "Bianchi", non se ne accorge.
- **Non sa a chi si riferisce un numero.** Se due persone si scambiano i numeri, può non accorgersene.
- **Non legge tutti i numeri.** Per esempio "centoventi" scritto in lettere, i numeri cinesi, o "la settimana scorsa".
- **Non funziona allo stesso modo in tutte le lingue.**
- **Non dice se un testo è stato scritto da un'intelligenza artificiale.**
- **Non dice se un testo è vero.** Se l'originale è sbagliato, lo strumento non lo sa.

# 6. I limiti di questa prova

- I documenti sono solo 14, tutti scritti da un'intelligenza artificiale. Nessuno è di un autore umano.
- Fuori dall'italiano c'erano solo uno o due documenti per lingua: non si può dire come va in ogni lingua.
- Chi ha scritto il programma, un'intelligenza artificiale, ha anche fatto la prova e contato i risultati. L'elenco delle modifiche invece veniva da fuori.
- Nessun altro ha ripetuto la prova.
- Non avevamo fissato un voto minimo. Il risultato quindi descrive, non promuove.
