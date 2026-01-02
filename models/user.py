from datetime import datetime

class User:
    """Modèle représentant un utilisateur."""
    
    def __init__(self, username, password_hash, user_id=None, created_at=None):
        """
        Initialise un utilisateur.
        
        Args:
            username (str): Nom d'utilisateur
            password_hash (str): Hash du mot de passe
            user_id (int, optional): ID de l'utilisateur
            created_at (str, optional): Date de création
        """
        self.id = user_id
        self.username = username
        self.password_hash = password_hash
        self.created_at = created_at or datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    def to_dict(self):
        """Convertit l'utilisateur en dictionnaire."""
        return {
            'id': self.id,
            'username': self.username,
            'password_hash': self.password_hash,
            'created_at': self.created_at
        }
    
    @staticmethod
    def from_row(row):
        """
        Crée un objet User à partir d'une ligne de base de données.
        
        Args:
            row: Ligne de résultat SQLite
        
        Returns:
            User: Instance de User
        """
        return User(
            username=row['username'],
            password_hash=row['password_hash'],
            user_id=row['id'],
            created_at=row['created_at']
        )
    
    def __repr__(self):
        """Représentation textuelle de l'utilisateur."""
        return f"User(id={self.id}, username='{self.username}', created_at='{self.created_at}')"