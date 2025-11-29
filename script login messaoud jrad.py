
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

# Configuration du navigateur
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

# URL de base
BASE_URL = "https://demoqa.com/login"

def test_login_sans_mot_de_passe():
    """
    Cas de Test 1: Login SANS mot de passe (champ mot de passe vide)
    Resultat attendu: La connexion doit etre empechee avec indication visuelle
    """
    print("\n" + "="*50)
    print("TEST 1: Login SANS mot de passe")
    print("="*50)
    
    try:
        # Etape 1: Naviguer vers la page de login
        driver.get(BASE_URL)
        time.sleep(2)
        print("✓ Navigation vers la page de login reussie")
        
        # Etape 2: Saisir un nom d'utilisateur
        username_field = wait.until(
            EC.presence_of_element_located((By.ID, "userName")))
        username_field.clear()
        username_field.send_keys("testuser")
        print("✓ Nom d'utilisateur saisi")
        
        # Etape 3: Laisser le champ mot de passe VIDE
        password_field = driver.find_element(By.ID, "password")
        password_field.clear()
        print("✓ Champ mot de passe laisse vide")
        
        # Etape 4: Cliquer sur le bouton Login
        login_button = driver.find_element(By.ID, "login")
        login_button.click()
        print("✓ Bouton Login clique")
        
        time.sleep(3)
        
        # Verification: L'utilisateur ne doit PAS etre connecte
        current_url = driver.current_url
        
        # Verifier si on est toujours sur la page de login
        if "login" in current_url:
            print("✓ L'utilisateur n'a pas ete connecte (comportement attendu)")
            
            # Chercher une bordure rouge (indication d'erreur)
            try:
                password_field = driver.find_element(By.ID, "password")
                border_color = password_field.value_of_css_property("border-color")
                
                if "rgb(220, 53, 69)" in border_color or "red" in border_color:
                    print("✓ Le champ mot de passe est marque en erreur (bordure rouge)")
                    print("✓ RESULTAT: PASS")
                else:
                    print("✓ La connexion a ete empechee")
                    print("✓ RESULTAT: PASS")
                    
            except Exception:
                print("✓ La connexion a ete empechee")
                print("✓ RESULTAT: PASS")
            
            driver.save_screenshot("test1_login_sans_mdp_PASS.png")
            
        else:
            print("✗ ERREUR: L'utilisateur a ete connecte sans mot de passe!")
            print("✗ RESULTAT: FAIL")
            driver.save_screenshot("test1_login_sans_mdp_FAIL.png")
            
    except Exception as e:
        print(f"✗ ERREUR lors du test: {str(e)}")
        print("✗ RESULTAT: FAIL")
        driver.save_screenshot("test1_login_sans_mdp_ERROR.png")


def test_login_identifiants_valides():
    """
    Cas de Test 2: Login avec nom d'utilisateur ET mot de passe valides
    Resultat attendu: Connexion reussie avec redirection vers le profil
    """
    print("\n" + "="*50)
    print("TEST 2: Login avec identifiants VALIDES")
    print("="*50)
    
    try:
        # Etape 1: Naviguer vers la page de login
        driver.get(BASE_URL)
        time.sleep(2)
        print("✓ Navigation vers la page de login reussie")
        
        # Etape 2: Saisir le nom d'utilisateur valide
        username_field = wait.until(
            EC.presence_of_element_located((By.ID, "userName")))
        username_field.clear()
        username_field.send_keys("testuser")
        print("✓ Nom d'utilisateur valide saisi")
        
        # Etape 3: Saisir le mot de passe valide
        password_field = driver.find_element(By.ID, "password")
        password_field.clear()
        password_field.send_keys("Test@123")
        print("✓ Mot de passe valide saisi")
        
        # Etape 4: Cliquer sur le bouton Login
        login_button = driver.find_element(By.ID, "login")
        login_button.click()
        print("✓ Bouton Login clique")
        
        time.sleep(3)
        
        # Verification: L'utilisateur doit etre connecte
        try:
            # Verifier si le bouton Logout est present
            logout_button = wait.until(
                EC.presence_of_element_located((By.ID, "submit")))
            print("✓ Bouton Logout detecte - Connexion reussie")
            print("✓ RESULTAT: PASS")
            driver.save_screenshot("test2_login_valide_PASS.png")
            
            # Retourner True pour indiquer que l'utilisateur est connecte
            return True
            
        except TimeoutException:
            # Alternative: verifier si on a quitte la page de login
            current_url = driver.current_url
            if "profile" in current_url or "login" not in current_url:
                print("✓ Redirection effectuee - Connexion reussie")
                print("✓ RESULTAT: PASS")
                driver.save_screenshot("test2_login_valide_PASS.png")
                return True
            else:
                print("✗ ERREUR: La connexion a echoue avec identifiants valides")
                print("✗ RESULTAT: FAIL")
                driver.save_screenshot("test2_login_valide_FAIL.png")
                return False
            
    except Exception as e:
        print(f"✗ ERREUR lors du test: {str(e)}")
        print("✗ RESULTAT: FAIL")
        driver.save_screenshot("test2_login_valide_ERROR.png")
        return False


def test_logout():
    """
    Fonction de Logout: Deconnexion apres une connexion reussie
    Cette fonction est executee entre le Test 2 et le Test 3
    """
    print("\n" + "="*50)
    print("FONCTION: Logout (Deconnexion)")
    print("="*50)
    
    try:
        # Attendre que le bouton Logout soit present et cliquable
        logout_button = wait.until(
            EC.element_to_be_clickable((By.ID, "submit")))
        print("✓ Bouton Logout detecte")
        
        # Cliquer sur le bouton Logout
        logout_button.click()
        print("✓ Bouton Logout clique")
        
        time.sleep(2)
        
        # Verifier que l'utilisateur est deconnecte (retour a la page login)
        current_url = driver.current_url
        if "login" in current_url:
            print("✓ Deconnexion reussie - Retour a la page de login")
            print("✓ L'utilisateur est maintenant deconnecte")
            driver.save_screenshot("logout_SUCCESS.png")
            return True
        else:
            print("✗ ERREUR: La deconnexion a echoue")
            driver.save_screenshot("logout_FAIL.png")
            return False
            
    except Exception as e:
        print(f"✗ ERREUR lors du logout: {str(e)}")
        driver.save_screenshot("logout_ERROR.png")
        return False


def test_login_identifiants_invalides():
    """
    Cas de Test 3: Login avec nom d'utilisateur ET mot de passe INVALIDES
    Resultat attendu: Connexion empechee avec message d'erreur affiche
    """
    print("\n" + "="*50)
    print("TEST 3: Login avec identifiants INVALIDES")
    print("="*50)
    
    try:
        # Etape 1: Naviguer vers la page de login
        driver.get(BASE_URL)
        time.sleep(2)
        print("✓ Navigation vers la page de login reussie")
        
        # Etape 2: Saisir un nom d'utilisateur INVALIDE
        username_field = wait.until(
            EC.presence_of_element_located((By.ID, "userName")))
        username_field.clear()
        username_field.send_keys("utilisateur_inexistant_123")
        print("✓ Nom d'utilisateur invalide saisi")
        
        # Etape 3: Saisir un mot de passe INVALIDE
        password_field = driver.find_element(By.ID, "password")
        password_field.clear()
        password_field.send_keys("MotDePasseInvalide@999")
        print("✓ Mot de passe invalide saisi")
        
        # Etape 4: Cliquer sur le bouton Login
        login_button = driver.find_element(By.ID, "login")
        login_button.click()
        print("✓ Bouton Login clique")
        
        time.sleep(3)
        
        # Verification: Un message d'erreur doit apparaitre
        try:
            # Chercher le message d'erreur specifique
            error_message = driver.find_element(By.ID, "name")
            error_text = error_message.text
            
            if "Invalid username or password!" in error_text:
                print(f"✓ Message d'erreur detecte: '{error_text}'")
                print("✓ La connexion a ete correctement empechee")
                print("✓ RESULTAT: PASS")
                driver.save_screenshot("test3_login_invalide_PASS.png")
            else:
                print(f"✗ Message d'erreur incorrect: '{error_text}'")
                print("✗ RESULTAT: FAIL")
                driver.save_screenshot("test3_login_invalide_FAIL.png")
                
        except Exception as e:
            # Verifier si on est reste sur la page de login
            current_url = driver.current_url
            if "login" in current_url:
                print("✓ La connexion a ete empechee (utilisateur reste sur login)")
                print("✓ RESULTAT: PASS")
                driver.save_screenshot("test3_login_invalide_PASS.png")
            else:
                print("✗ ERREUR CRITIQUE: Connexion reussie avec identifiants invalides!")
                print("✗ RESULTAT: FAIL - Faille de securite majeure")
                driver.save_screenshot("test3_login_invalide_FAIL.png")
            
    except Exception as e:
        print(f"✗ ERREUR lors du test: {str(e)}")
        print("✗ RESULTAT: FAIL")
        driver.save_screenshot("test3_login_invalide_ERROR.png")


# Execution des tests
if __name__ == "__main__":
    print("\n" + "="*70)
    print(" "*15 + "TESTS AUTOMATISES - FONCTIONNALITE LOGIN")
    print(" "*15 + "Site: DemoQA (https://demoqa.com/login)")
    print(" "*15 + "Auteur: Messaoud Jrad - Classe: 3 BIS 5")
    print("="*70)
    
    try:
        # Executer Test 1: Login sans mot de passe
        test_login_sans_mot_de_passe()
        
        # Executer Test 2: Login avec identifiants valides
        user_connected = test_login_identifiants_valides()
        
        # Si l'utilisateur est connecte, effectuer le logout
        if user_connected:
            test_logout()
        
        # Executer Test 3: Login avec identifiants invalides
        test_login_identifiants_invalides()
        
        print("\n" + "="*70)
        print(" "*20 + "TOUS LES TESTS SONT TERMINES")
        print(" "*15 + "Consultez les screenshots pour les details")
        print("="*70)
        
    except Exception as e:
        print(f"\n✗ ERREUR CRITIQUE: {str(e)}")
    
    finally:
        # Fermer le navigateur
        time.sleep(2)
        driver.quit()
        print("\n✓ Navigateur ferme avec succes.")