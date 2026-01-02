#!/usr/bin/env python3
"""
Application principale de gestion des mots de passe.
"""

from config.database import Database
from services.user_service import UserService
from services.hash_service import HashService
import sys

def print_menu():
    """Affiche le menu principal."""
    print("\n" + "="*50)
    print("   GESTIONNAIRE DE MOTS DE PASSE")
    print("="*50)
    print("1. Créer un nouvel utilisateur")
    print("2. Authentifier un utilisateur")
    print("3. Lister tous les utilisateurs")
    print("4. Rechercher un utilisateur")
    print("5. Supprimer un utilisateur")
    print("6. Afficher le hash d'un mot de passe")
    print("0. Quitter")
    print("="*50)

def create_user(user_service):
    """Crée un nouvel utilisateur."""
    print("\n--- CRÉER UN NOUVEL UTILISATEUR ---")
    username = input("Nom d'utilisateur : ").strip()
    
    if not username:
        print("✗ Le nom d'utilisateur ne peut pas être vide")
        return
    
    password = input("Mot de passe : ")
    
    if not password:
        print("✗ Le mot de passe ne peut pas être vide")
        return
    
    user = user_service.create_user(username, password)
    
    if user:
        print(f"\nHash SHA-256 du mot de passe : {user.password_hash}")

def authenticate_user(user_service):
    """Authentifie un utilisateur."""
    print("\n--- AUTHENTIFICATION ---")
    username = input("Nom d'utilisateur : ").strip()
    password = input("Mot de passe : ")
    
    if user_service.authenticate_user(username, password):
        print("✓ Authentification réussie !")
    else:
        print("✗ Authentification échouée - Identifiants incorrects")

def list_users(user_service):
    """Liste tous les utilisateurs."""
    print("\n--- LISTE DES UTILISATEURS ---")
    users = user_service.get_all_users()
    
    if not users:
        print("Aucun utilisateur enregistré")
        return
    
    print(f"\nNombre total d'utilisateurs : {len(users)}\n")
    print(f"{'ID':<5} {'Nom d\'utilisateur':<20} {'Date de création':<20} {'Hash (premiers 16 car.)'}")
    print("-" * 80)
    
    for user in users:
        hash_preview = user.password_hash[:16] + "..."
        print(f"{user.id:<5} {user.username:<20} {user.created_at:<20} {hash_preview}")

def search_user(user_service):
    """Recherche un utilisateur."""
    print("\n--- RECHERCHER UN UTILISATEUR ---")
    username = input("Nom d'utilisateur à rechercher : ").strip()
    
    user = user_service.get_user_by_username(username)
    
    if user:
        print(f"\n✓ Utilisateur trouvé :")
        print(f"  ID : {user.id}")
        print(f"  Nom d'utilisateur : {user.username}")
        print(f"  Hash SHA-256 : {user.password_hash}")
        print(f"  Date de création : {user.created_at}")
    else:
        print(f"✗ Utilisateur '{username}' non trouvé")

def delete_user(user_service):
    """Supprime un utilisateur."""
    print("\n--- SUPPRIMER UN UTILISATEUR ---")
    username = input("Nom d'utilisateur à supprimer : ").strip()
    
    confirmation = input(f"Êtes-vous sûr de vouloir supprimer '{username}' ? (oui/non) : ").strip().lower()
    
    if confirmation == "oui":
        user_service.delete_user(username)
    else:
        print("Suppression annulée")

def show_hash():
    """Affiche le hash d'un mot de passe sans le sauvegarder."""
    print("\n--- AFFICHER LE HASH D'UN MOT DE PASSE ---")
    password = input("Mot de passe : ")
    
    if password:
        hash_value = HashService.hash_password(password)
        print(f"\nHash SHA-256 : {hash_value}")
        print(f"Longueur : {len(hash_value)} caractères hexadécimaux")
    else:
        print("✗ Le mot de passe ne peut pas être vide")

def main():
    """Fonction principale de l'application."""
    
    # Initialiser la base de données
    db = Database()
    db.connect()
    
    # Créer les tables si elles n'existent pas
    cursor = db.get_cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    db.commit()
    
    # Initialiser le service utilisateur
    user_service = UserService(db)
    
    # Boucle principale
    while True:
        try:
            print_menu()
            choice = input("\nVotre choix : ").strip()
            
            if choice == "1":
                create_user(user_service)
            elif choice == "2":
                authenticate_user(user_service)
            elif choice == "3":
                list_users(user_service)
            elif choice == "4":
                search_user(user_service)
            elif choice == "5":
                delete_user(user_service)
            elif choice == "6":
                show_hash()
            elif choice == "0":
                print("\nAu revoir !")
                break
            else:
                print("✗ Choix invalide, veuillez réessayer")
                
        except KeyboardInterrupt:
            print("\n\nInterruption détectée. Au revoir !")
            break
        except Exception as e:
            print(f"\n✗ Erreur inattendue : {e}")
    
    # Fermer la connexion
    db.disconnect()

if __name__ == "__main__":
    main()