"""
Module de Cryptage Affine
Formule mathématique : C(x) = (ax + b) mod 26
Où :
- x : valeur numérique du caractère (A=0, B=1, ..., Z=25)
- a : clé multiplicative (doit être coprime avec 26)
- b : clé additive (offset)
- C(x) : caractère chiffré
"""

import math
from typing import Tuple, Optional


class CiphreAffine:
    """Classe pour gérer le chiffrement et déchiffrement affine"""
    
    # Lettres disponibles
    ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    TAILLE_ALPHABET = len(ALPHABET)
    
    def __init__(self, a: int, b: int):
        """
        Initialise le chiffre affine avec les clés a et b
        
        Args:
            a: clé multiplicative (doit être coprime avec 26)
            b: clé additive
            
        Raises:
            ValueError: si 'a' n'est pas coprime avec 26
        """
        if math.gcd(a, self.TAILLE_ALPHABET) != 1:
            raise ValueError(
                f"La clé 'a' ({a}) doit être coprime avec 26. "
                f"pgcd({a}, 26) = {math.gcd(a, self.TAILLE_ALPHABET)}"
            )
        
        self.a = a
        self.b = b
        self.a_inverse = self._calculer_inverse_multiplicatif()
    
    def _calculer_inverse_multiplicatif(self) -> int:
        """
        Calcule l'inverse multiplicatif de 'a' modulo 26
        Utilise l'algorithme d'Euclide étendu
        
        Returns:
            L'inverse multiplicatif de a modulo 26
        """
        for i in range(1, self.TAILLE_ALPHABET):
            if (self.a * i) % self.TAILLE_ALPHABET == 1:
                return i
        return None
    
    def _char_vers_index(self, char: str) -> int:
        """Convertit un caractère en index (A=0, B=1, ..., Z=25)"""
        return self.ALPHABET.index(char.upper())
    
    def _index_vers_char(self, index: int) -> str:
        """Convertit un index en caractère"""
        return self.ALPHABET[index % self.TAILLE_ALPHABET]
    
    def chiffrer_caractere(self, char: str) -> str:
        """
        Chiffre un caractère unique
        
        Formule : C(x) = (a*x + b) mod 26
        
        Args:
            char: caractère à chiffrer
            
        Returns:
            Caractère chiffré
        """
        if not char.isalpha():
            return char  # Retourne les caractères non-alphabétiques inchangés
        
        x = self._char_vers_index(char)
        c = (self.a * x + self.b) % self.TAILLE_ALPHABET
        return self._index_vers_char(c)
    
    def dechiffrer_caractere(self, char: str) -> str:
        """
        Déchiffre un caractère unique
        
        Formule inverse : x = a_inverse * (C(x) - b) mod 26
        
        Args:
            char: caractère à déchiffrer
            
        Returns:
            Caractère déchiffré
        """
        if not char.isalpha():
            return char  # Retourne les caractères non-alphabétiques inchangés
        
        y = self._char_vers_index(char)
        x = (self.a_inverse * (y - self.b)) % self.TAILLE_ALPHABET
        return self._index_vers_char(x)
    
    def chiffrer(self, texte: str, conserver_espaces: bool = True) -> str:
        """
        Chiffre un texte entier
        
        Args:
            texte: texte à chiffrer
            conserver_espaces: si True, conserve les espaces et la ponctuation
            
        Returns:
            Texte chiffré
        """
        if conserver_espaces:
            return "".join(self.chiffrer_caractere(c) for c in texte)
        else:
            # Supprime les espaces et caractères non-alphabétiques
            texte_clean = "".join(c for c in texte if c.isalpha())
            return "".join(self.chiffrer_caractere(c) for c in texte_clean)
    
    def dechiffrer(self, texte: str, conserver_espaces: bool = True) -> str:
        """
        Déchiffre un texte entier
        
        Args:
            texte: texte à déchiffrer
            conserver_espaces: si True, conserve les espaces et la ponctuation
            
        Returns:
            Texte déchiffré
        """
        if conserver_espaces:
            return "".join(self.dechiffrer_caractere(c) for c in texte)
        else:
            # Supprime les espaces et caractères non-alphabétiques
            texte_clean = "".join(c for c in texte if c.isalpha())
            return "".join(self.dechiffrer_caractere(c) for c in texte_clean)
    
    def obtenir_info_cles(self) -> dict:
        """Retourne les informations sur les clés utilisées"""
        return {
            "a": self.a,
            "b": self.b,
            "a_inverse": self.a_inverse,
            "pgcd(a, 26)": math.gcd(self.a, self.TAILLE_ALPHABET)
        }
    
    @staticmethod
    def lister_cles_valides() -> list:
        """
        Liste toutes les valeurs possibles de 'a' (coprime avec 26)
        
        Returns:
            Liste des valeurs valides pour 'a'
        """
        return [i for i in range(1, 26) if math.gcd(i, 26) == 1]
