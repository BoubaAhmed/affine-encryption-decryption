"""
Script de test pour le module de Cryptage Affine
Démontre l'utilisation des fonctions de chiffrement et déchiffrement
"""

from affine_cipher import CiphreAffine

def test_chiffrement_simple():
    """Test simple de chiffrement/déchiffrement"""
    print("=" * 60)
    print("TEST 1: Chiffrement Simple")
    print("=" * 60)
    
    a, b = 5, 8
    cipher = CiphreAffine(a, b)
    
    message = "HELLO"
    message_chiffre = cipher.chiffrer(message, conserver_espaces=False)
    message_dechiffre = cipher.dechiffrer(message_chiffre, conserver_espaces=False)
    
    print(f"Clés: a = {a}, b = {b}")
    print(f"Message original   : {message}")
    print(f"Message chiffré    : {message_chiffre}")
    print(f"Message déchiffré  : {message_dechiffre}")
    print(f"Vérification: {'✓ OK' if message == message_dechiffre else '✗ ERREUR'}")
    print()

def test_phrase_longue():
    """Test avec une phrase longue"""
    print("=" * 60)
    print("TEST 2: Phrase Longue avec Espaces")
    print("=" * 60)
    
    a, b = 3, 5
    cipher = CiphreAffine(a, b)
    
    message = "BONJOUR TOUT LE MONDE"
    message_chiffre = cipher.chiffrer(message, conserver_espaces=True)
    message_dechiffre = cipher.dechiffrer(message_chiffre, conserver_espaces=True)
    
    print(f"Clés: a = {a}, b = {b}")
    print(f"Message original   : {message}")
    print(f"Message chiffré    : {message_chiffre}")
    print(f"Message déchiffré  : {message_dechiffre}")
    print(f"Vérification: {'✓ OK' if message == message_dechiffre else '✗ ERREUR'}")
    print()

def test_detail_caractere():
    """Test avec affichage détaillé pour chaque caractère"""
    print("=" * 60)
    print("TEST 3: Détail du Calcul pour Chaque Caractère")
    print("=" * 60)
    
    a, b = 5, 8
    cipher = CiphreAffine(a, b)
    
    message = "AFFINE"
    print(f"Clés: a = {a}, b = {b}")
    print(f"Inverse multiplicatif (a⁻¹): {cipher.a_inverse}")
    print()
    
    print("Chiffrement :")
    print(f"{'Char':<6} {'Index x':<10} {'Calcul':<25} {'Index C(x)':<12} {'Char C(x)':<10}")
    print("-" * 63)
    
    for char in message:
        x = cipher._char_vers_index(char)
        c = (a * x + b) % 26
        char_c = cipher._index_vers_char(c)
        calcul = f"({a}*{x}+{b})%26 = {a*x+b}%26"
        print(f"{char:<6} {x:<10} {calcul:<25} {c:<12} {char_c:<10}")
    
    print()
    print("Déchiffrement :")
    message_chiffre = cipher.chiffrer(message, conserver_espaces=False)
    print(f"{'Char C':<6} {'Index y':<10} {'Calcul':<25} {'Index x':<12} {'Char x':<10}")
    print("-" * 63)
    
    for char in message_chiffre:
        y = cipher._char_vers_index(char)
        x = (cipher.a_inverse * (y - b)) % 26
        char_x = cipher._index_vers_char(x)
        calcul = f"({cipher.a_inverse}*({y}-{b}))%26 = {cipher.a_inverse*(y-b)}%26"
        print(f"{char:<6} {y:<10} {calcul:<25} {x:<12} {char_x:<10}")
    
    print()

def test_cles_invalides():
    """Test avec des clés invalides"""
    print("=" * 60)
    print("TEST 4: Gestion des Clés Invalides")
    print("=" * 60)
    
    cles_invalides = [2, 4, 6, 8, 10, 12, 13, 14, 16, 18, 20, 22, 24, 26]
    
    print("Tentative de création avec des clés non-coprime avec 26 :")
    for a in cles_invalides[:5]:  # Tester les 5 premiers
        try:
            cipher = CiphreAffine(a, 5)
            print(f"  a = {a}: ✓ Accepté")
        except ValueError as e:
            print(f"  a = {a}: ✗ Rejeté - {str(e)[:50]}...")
    print()

def test_cles_valides():
    """Liste les clés valides"""
    print("=" * 60)
    print("TEST 5: Clés Valides pour 'a'")
    print("=" * 60)
    
    cles_valides = CiphreAffine.lister_cles_valides()
    print(f"Clés valides (coprime avec 26): {cles_valides}")
    print(f"Nombre total de clés valides: {len(cles_valides)}")
    print(f"Nombre total de combinaisons possibles: {len(cles_valides)} × 26 = {len(cles_valides) * 26}")
    print()

def test_minuscules_ponctuation():
    """Test avec minuscules et ponctuation"""
    print("=" * 60)
    print("TEST 6: Minuscules et Ponctuation")
    print("=" * 60)
    
    a, b = 7, 10
    cipher = CiphreAffine(a, b)
    
    message = "Hello, World! Comment allez-vous?"
    message_chiffre = cipher.chiffrer(message, conserver_espaces=True)
    message_dechiffre = cipher.dechiffrer(message_chiffre, conserver_espaces=True)
    
    print(f"Clés: a = {a}, b = {b}")
    print(f"Message original   : {message}")
    print(f"Message chiffré    : {message_chiffre}")
    print(f"Message déchiffré  : {message_dechiffre}")
    print(f"Vérification: {'✓ OK' if message.upper() == message_dechiffre else '✗ ERREUR'}")
    print()

def test_info_cles():
    """Affiche les informations sur les clés"""
    print("=" * 60)
    print("TEST 7: Informations sur les Clés")
    print("=" * 60)
    
    a, b = 5, 8
    cipher = CiphreAffine(a, b)
    info = cipher.obtenir_info_cles()
    
    print(f"Clé multiplicative (a): {info['a']}")
    print(f"Clé additive (b): {info['b']}")
    print(f"Inverse multiplicatif (a⁻¹): {info['a_inverse']}")
    print(f"PGCD(a, 26): {info['pgcd(a, 26)']}")
    
    # Vérification de l'inverse
    verification = (a * info['a_inverse']) % 26
    print(f"\nVérification: ({a} × {info['a_inverse']}) mod 26 = {verification}")
    print(f"Résultat: {'✓ Correct (1)' if verification == 1 else '✗ Erreur'}")
    print()

if __name__ == "__main__":
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 58 + "║")
    print("║" + " " * 10 + "Tests du Module de Cryptage Affine" + " " * 14 + "║")
    print("║" + " " * 58 + "║")
    print("╚" + "=" * 58 + "╝")
    print("\n")
    
    test_cles_valides()
    test_chiffrement_simple()
    test_phrase_longue()
    test_detail_caractere()
    test_cles_invalides()
    test_minuscules_ponctuation()
    test_info_cles()
    
    print("=" * 60)
    print("Tous les tests sont terminés!")
    print("=" * 60)
