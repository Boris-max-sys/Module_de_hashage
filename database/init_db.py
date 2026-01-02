import sqlite3
import sys
import os

# Ajouter le répertoire parent au path pour les imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.database import Database

def init_database():
    """Initialise la base de données et crée les tables nécessaires."""
    
    print("Initialisation de la base de données...")
    
    db = Database()
    db.connect()
    
    try:
        cursor = db.get_cursor()
        
        # Créer la table users
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Créer un index sur le username pour optimiser les recherches
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_username ON users(username)
        ''')
        
        db.commit()
        print("✓ Base de données initialisée avec succès")
        print(f"✓ Fichier de base de données : {db.db_path}")
        
    except sqlite3.Error as e:
        print(f"✗ Erreur lors de l'initialisation de la base de données : {e}")
        db.rollback()
    finally:
        db.disconnect()

if __name__ == "__main__":
    init_database()