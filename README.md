# Projet de Cryptage Affine

## Description

Projet complet de cryptographie pour le module de Sécurité/Cryptographie. Implémentation du chiffrement affine avec une interface Streamlit interactive.

## Objectifs

- Implémenter le chiffrement et déchiffrement affine
- Utiliser la formule mathématique : C(x) = (a·x + b) mod 26
- Créer une application Streamlit détaillée et interactive
- Fournir des outils de test complets

## Structure du Projet

```
Cryptage Affine/
├── affine_cipher.py      # Module principal avec la classe CiphreAffine
├── app_streamlit.py      # Application Streamlit interactive
├── test_affine.py        # Suite de tests complète
├── requirements.txt      # Dépendances du projet
└── README.md            # Ce fichier
```

## Installation et Utilisation

### 1. Installation des dépendances

```bash
pip install -r requirements.txt
```

### 2. Lancer la suite de tests

```bash
python test_affine.py
```

### 3. Lancer l'application Streamlit

```bash
streamlit run app_streamlit.py
```

## Structure du Code

### Module `affine_cipher.py`

#### Classe : `CiphreAffine`

Responsable du chiffrement et déchiffrement affine.

**Attributs :**

- `a` : clé multiplicative (doit être coprime avec 26)
- `b` : clé additive (entre 0 et 25)
- `a_inverse` : inverse multiplicatif de `a` modulo 26

**Méthodes principales :**

```python
# Chiffrement
cipher.chiffrer(texte, conserver_espaces=True) -> str
cipher.chiffrer_caractere(char) -> str

# Déchiffrement
cipher.dechiffrer(texte, conserver_espaces=True) -> str
cipher.dechiffrer_caractere(char) -> str

# Utilitaires
cipher.obtenir_info_cles() -> dict
CiphreAffine.lister_cles_valides() -> list
```

**Exemple d'utilisation :**

```python
from affine_cipher import CiphreAffine

# Créer une instance
cipher = CiphreAffine(a=5, b=8)

# Chiffrer un message
message = "HELLO"
message_chiffre = cipher.chiffrer(message)
print(message_chiffre)  # "RCLLA"

# Déchiffrer un message
message_dechiffre = cipher.dechiffrer(message_chiffre)
print(message_dechiffre)  # "HELLO"
```

## Formule Mathématique

### Chiffrement

$$C(x) = (a \cdot x + b) \bmod 26$$

Où :

- **x** : valeur numérique du caractère (A=0, B=1, ..., Z=25)
- **a** : clé multiplicative (doit être coprime avec 26)
- **b** : clé additive (offset)
- **C(x)** : valeur numérique du caractère chiffré

### Déchiffrement

$$x = a^{-1} \cdot (C(x) - b) \bmod 26$$

Où **a⁻¹** est l'inverse multiplicatif de **a** modulo 26

## Contraintes sur les Clés

### Clé multiplicative (a)

- Doit être coprime avec 26 : pgcd(a, 26) = 1
- Valeurs valides : **1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25**
- Total : 12 valeurs possibles

### Clé additive (b)

- Peut être n'importe quelle valeur entre 0 et 25
- Total : 26 valeurs possibles

**Nombre total de clés possibles : 12 × 26 = 312**

ATTENTION : **Le chiffrement affine n'est PAS sûr pour les données sensibles !**

Raisons :

- Seulement 312 clés possibles (facile à casser par force brute)
- Les motifs linguistiques sont préservés (analyse de fréquence)
- C'est une généralisation du chiffre de César (vulnérable)

**Utilisation :** À titre éducatif uniquement.

## Tableau des Clés Valides

| a   | a⁻¹ | pgcd(a,26) |
| --- | --- | ---------- |
| 1   | 1   | 1          |
| 3   | 9   | 1          |
| 5   | 21  | 1          |
| 7   | 15  | 1          |
| 9   | 3   | 1          |
| 11  | 19  | 1          |
| 15  | 7   | 1          |
| 17  | 23  | 1          |
| 19  | 11  | 1          |
| 21  | 5   | 1          |
| 23  | 17  | 1          |
| 25  | 25  | 1          |

## Exemples de Test

### Test 1 : Chiffrement Simple

```python
cipher = CiphreAffine(5, 8)
message = "HELLO"
chiffre = cipher.chiffrer(message)  # "RCLLA"
dechiffre = cipher.dechiffrer(chiffre)  # "HELLO"
```

### Test 2 : Calcul Détaillé

Pour a=5, b=8, chiffrer "A" :

- x = 0 (A est le 1er caractère)
- C(0) = (5 × 0 + 8) mod 26 = 8
- Index 8 = "I"
- **A → I**

Pour déchiffrer "I" :

- y = 8 (I est le 9e caractère)
- a⁻¹ = 21 (inverse de 5 mod 26)
- x = 21 × (8 - 8) mod 26 = 0
- Index 0 = "A"
- **I → A**

## Application Streamlit

L'application fournit une interface interactive avec :

- **Mode Chiffrement** : Chiffrez du texte avec visualisation détaillée
- **Mode Déchiffrement** : Déchiffrez du texte avec étapes de calcul
- **Mode À propos** : Documentation mathématique et exemples
- **Tableau de conversion** : Voir la transformation caractère par caractère
- **Sélection des clés** : Interface intuitive pour choisir a et b

### Fonctionnalités

- Interface utilisateur moderne et réactive
- Tableaux détaillés avec les calculs intermédiaires
- Sélection facile des clés valides
- Copie du résultat en un clic
- Documentation intégrée et formules mathématiques
- Support des espaces et de la ponctuation

## Documentation Mathématique

La théorie complète du chiffrement affine est disponible dans l'application Streamlit :

- Définition et principes
- Formules mathématiques détaillées
- Contraintes sur les clés
- Analyse de sécurité
- Exemples complets

## Auteur

Projet réalisé pour le module de Cryptographie - Master SIE, Semestre 3

## License

Ce projet est fourni à titre éducatif.

---

**Note :** Pour toute question ou amélioration, consultez le code source commenté.
"# affine-encryption-decryption" 
