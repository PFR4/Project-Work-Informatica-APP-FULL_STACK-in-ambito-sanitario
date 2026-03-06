from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

# Inizializzazione dell'applicazione Flask
app = Flask(__name__)
CORS(app) # <--- COLLEGAMENTO 1: Permette al Frontend (HTML) di parlare con questo Backend

# Configurazione del Database SQLite (creerà il file clinic.db)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'clinic.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inizializzazione del Database
db = SQLAlchemy(app)

# Modello del Database (corrisponde alla tua tabella del diagramma ER)
class Prenotazione(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    paziente = db.Column(db.String(100), nullable=False)
    data_nascita = db.Column(db.String(20), nullable=False) 
    data_visita = db.Column(db.String(20), nullable=False)
    specialistica = db.Column(db.String(100), nullable=False)
    dottore= db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {"id": self.id, "paziente": self.paziente,"data_nascita": self.data_nascita, "data_visita": self.data_visita,"dottore": self.dottore, "specialistica": self.specialistica}

# Crea le tabelle nel database se non esistono
with app.app_context():
    db.create_all()

# --- ROTTE API ---

@app.route('/api/prenota', methods=['POST']) # <--- COLLEGAMENTO 2: Indirizzo che riceve i dati dal JS
def crea_prenotazione():
    dati = request.json # Riceve il pacchetto JSON inviato da script.js
    
    # Validazione minima
    if not dati or 'paziente' not in dati or 'data' not in dati:
        return jsonify({"stato": "errore", "messaggio": "Dati mancanti!"}), 400

    # Crea un nuovo oggetto Prenotazione
    nuova_prenotazione = Prenotazione(
        paziente=dati['paziente'],
        data_nascita=dati['data_nascita'],
        data_visita=dati['data'],
        specialistica=dati.get('specialistica', 'Generale'),
        dottore=dati['dottore']
    )

    # Salva nel database SQLite
    try:
        db.session.add(nuova_prenotazione)
        db.session.commit()
        # Risposta di successo inviata indietro al JS
        return jsonify({
            "stato": "successo", 
            "messaggio": f"Prenotazione per {dati['paziente']} salvata!",
            "id_prenotazione": nuova_prenotazione.id
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"stato": "errore", "messaggio": str(e)}), 500

if __name__ == '__main__':
    # Avvia il server locale sulla porta 5000
    app.run(debug=True, port=5000)