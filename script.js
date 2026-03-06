// Funzione attivata dal click sul pulsante nell'HTML
async function inviaPrenotazione() {
    // 1. Recupero dei dati dall'interfaccia HTML usando gli ID
    const nomePaziente = document.getElementById('paziente').value;
    const dataNascita= document.getElementById('nascita').value;
    const dataVisita = document.getElementById('data').value;
    const specialistica = document.getElementById('specialistica').value;
    const doc = document.getElementById('dottore').value;
    const boxMessaggio = document.getElementById('messaggioRisposta');

    // Controllo di validità base
    if (!nomePaziente || !dataVisita) {
        mostraMessaggio("Per favore, compila tutti i campi obbligatori.", "error");
        return;
    }

    // 2. Preparazione del pacchetto JSON da inviare
    const datiDellaPrenotazione = {
        paziente: nomePaziente,
        data_nascita: dataNascita,
        data: dataVisita,
        specialistica: specialistica,
        dottore: doc
    };

    console.log("Invio dati al server:", datiDellaPrenotazione);

    try {
        // 3. Spedizione dei dati al Backend Python (Flask)
        //L'indirizzo deve corrispondere alla rotta definita in app.py
        const risposta = await fetch('http://127.0.0.1:5000/api/prenota', {
            method: 'POST', // Metodo HTTP per inviare dati
            headers: {
                'Content-Type': 'application/json' // Diciamo al server che inviamo JSON
            },
            body: JSON.stringify(datiDellaPrenotazione) // Trasforma l'oggetto JS in stringa JSON
        });

        // 4. Ricezione della risposta dal server
        const risultatoJSON = await risposta.json();

        // 5. Gestione della risposta nell'interfaccia
        if (risposta.ok && risultatoJSON.stato === "successo") {
            mostraMessaggio(risultatoJSON.messaggio, "success");
            // Reset del form dopo il successo
            document.getElementById('paziente').value = '';
            document.getElementById('data').value = '';
        } else {
            mostraMessaggio("Errore dal server: " + risultatoJSON.messaggio, "errore");
        }

    } catch (errore) {
        // Gestione degli errori di connessione (es: server Python spento)
        console.error("Errore di rete:", errore);
        mostraMessaggio("Errore di connessione: Python è spento! Accendi il terminale.", "error");
    }
}

// Funzione di utilità per mostrare messaggi sullo schermo
function mostraMessaggio(testo, tipo) {
    const boxMessaggio = document.getElementById('messaggioRisposta');
    boxMessaggio.textContent = testo;
    boxMessaggio.className = "alert"; // Reset classi

    if (tipo === "success") {
        boxMessaggio.classList.add('alert-success');
    } else {
        boxMessaggio.classList.add('alert-error');
    }
    
    boxMessaggio.classList.remove('hidden');
}