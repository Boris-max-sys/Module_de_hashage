import sqlite3
import os

class Database:
    """Classe pour gérer la connexion à la base de données."""
    
    def __init__(self, db_name='password_manager.db'):
        """
        Initialise la connexion à la base de données.
        
        Args:
            db_name (str): Nom du fichier de base de données
        """
        # Créer le dossier database s'il n'existe pas
        db_folder = 'database'
        if not os.path.exists(db_folder):
            os.makedirs(db_folder)
        
        self.db_path = os.path.join(db_folder, db_name)
        self.connection = None
    
    def connect(self):
        """Établit la connexion à la base de données."""
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            return self.connection
        except sqlite3.Error as e:
            print(f"Erreur de connexion à la base de données : {e}")
            return None
    
    def disconnect(self):
        """Ferme la connexion à la base de données."""
        if self.connection:
            self.connection.close()
    
    def get_cursor(self):
        """Retourne un curseur pour exécuter des requêtes."""
        if not self.connection:
            self.connect()
        return self.connection.cursor()
    
    def commit(self):
        """Valide les modifications dans la base de données."""
        if self.connection:
            self.connection.commit()
    
    def rollback(self):
        """Annule les modifications non validées."""
        if self.connection:
            self.connection.rollback()