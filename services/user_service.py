import sqlite3
from models.user import User
from services.hash_service import HashService

class UserService:
    """Service pour gérer les opérations sur les utilisateurs."""
    
    def __init__(self, database):
        """
        Initialise le service utilisateur.
        
        Args:
            database: Instance de la classe Database
        """
        self.db = database
    
    def create_user(self, username, password):
        """
        Crée un nouvel utilisateur avec un mot de passe hashé.
        
        Args:
            username (str): Nom d'utilisateur
            password (str): Mot de passe en clair
        
        Returns:
            User: L'utilisateur créé ou None en cas d'erreur
        """
        try:
            # Vérifier si l'utilisateur existe déjà
            if self.get_user_by_username(username):
                print(f"Erreur : L'utilisateur '{username}' existe déjà")
                return None
            
            # Hasher le mot de passe
            password_hash = HashService.hash_password(password)
            
            # Créer l'objet User
            user = User(username=username, password_hash=password_hash)
            
            # Insérer dans la base de données
            cursor = self.db.get_cursor()
            cursor.execute('''
                INSERT INTO users (username, password_hash, created_at)
                VALUES (?, ?, ?)
            ''', (user.username, user.password_hash, user.created_at))
            
            user.id = cursor.lastrowid
            self.db.commit()
            
            print(f"✓ Utilisateur '{username}' créé avec succès (ID: {user.id})")
            return user
            
        except sqlite3.Error as e:
            print(f"Erreur lors de la création de l'utilisateur : {e}")
            self.db.rollback()
            return None
    
    def get_user_by_username(self, username):
        """
        Récupère un utilisateur par son nom d'utilisateur.
        
        Args:
            username (str): Nom d'utilisateur
        
        Returns:
            User: L'utilisateur trouvé ou None
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
            row = cursor.fetchone()
            
            if row:
                return User.from_row(row)
            return None
            
        except sqlite3.Error as e:
            print(f"Erreur lors de la recherche de l'utilisateur : {e}")
            return None
    
    def get_user_by_id(self, user_id):
        """
        Récupère un utilisateur par son ID.
        
        Args:
            user_id (int): ID de l'utilisateur
        
        Returns:
            User: L'utilisateur trouvé ou None
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
            row = cursor.fetchone()
            
            if row:
                return User.from_row(row)
            return None
            
        except sqlite3.Error as e:
            print(f"Erreur lors de la recherche de l'utilisateur : {e}")
            return None
    
    def get_all_users(self):
        """
        Récupère tous les utilisateurs.
        
        Returns:
            list: Liste des utilisateurs
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute('SELECT * FROM users ORDER BY created_at DESC')
            rows = cursor.fetchall()
            
            return [User.from_row(row) for row in rows]
            
        except sqlite3.Error as e:
            print(f"Erreur lors de la récupération des utilisateurs : {e}")
            return []
    
    def authenticate_user(self, username, password):
        """
        Authentifie un utilisateur.
        
        Args:
            username (str): Nom d'utilisateur
            password (str): Mot de passe en clair
        
        Returns:
            bool: True si l'authentification réussit, False sinon
        """
        user = self.get_user_by_username(username)
        if not user:
            return False
        
        return HashService.verify_password(password, user.password_hash)
    
    def delete_user(self, username):
        """
        Supprime un utilisateur.
        
        Args:
            username (str): Nom d'utilisateur
        
        Returns:
            bool: True si la suppression réussit, False sinon
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute('DELETE FROM users WHERE username = ?', (username,))
            self.db.commit()
            
            if cursor.rowcount > 0:
                print(f"✓ Utilisateur '{username}' supprimé avec succès")
                return True
            else:
                print(f"Erreur : Utilisateur '{username}' non trouvé")
                return False
                
        except sqlite3.Error as e:
            print(f"Erreur lors de la suppression de l'utilisateur : {e}")
            self.db.rollback()
            return False