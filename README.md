# Giacomo Nero

Applicazione Kivy per esercitarsi con il Blackjack, il conteggio Hi-Lo e la gestione di una sessione simulata. L'interfaccia è pensata per smartphone in verticale e funziona anche su desktop.

## Avvio su desktop

Con un'installazione di Python compatibile con Kivy 2.2.1, creare un ambiente virtuale:

```shell
python -m venv .venv
```

Attivare l'ambiente secondo il sistema operativo, quindi:

```shell
python -m pip install -r requirements.txt
python main.py
```

All'avvio scegliere lingua, numero di mazzi intero da 1 a 8, bankroll e puntata minima. Le schermate principali scorrono verticalmente quando non c'è spazio sufficiente.

## Utilizzo

- Selezionare **Banco**, **Io** o **Tavolo** prima di inserire una carta; **Cancella** rimuove l'ultima carta della sezione selezionata.
- La schermata mostra conteggi, mano corrente, suggerimento e riepilogo della sessione.
- Registrare il risultato per aggiornare il bankroll; con più mani usare le frecce per navigare tra gli split.
- In **Setup** è possibile iniziare un nuovo shoe o resettare i dati, previa conferma.

La preferenza di lingua viene salvata; **la sessione e il bankroll non vengono salvati automaticamente**.

## Test

I test della logica non richiedono Kivy:

```shell
python -m unittest discover -s tests -v
```

Coprono casi di conteggio, risultati, coppia di assi e alternative al raddoppio. Non sostituiscono la verifica delle regole del tavolo o i test dell'interfaccia su dispositivo.

## Android

La configurazione Buildozer è in `buildozer.spec`. La compilazione Android richiede un ambiente Buildozer compatibile, normalmente Linux o WSL, con SDK e NDK Android. Le versioni e i percorsi della configurazione potrebbero richiedere aggiornamenti per la propria installazione.

## Avvertenze

Progetto personale a scopo educativo: i suggerimenti dipendono dalle regole implementate e non garantiscono vincite. Le regole di Blackjack variano a seconda del tavolo. L'uso di dispositivi elettronici durante il gioco può essere vietato dal regolamento del locale o dalla legge applicabile.