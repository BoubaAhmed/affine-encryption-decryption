"""
Application Streamlit pour le Cryptage Affine
Interface interactive et détaillée pour le chiffrement/déchiffrement affine
"""

import streamlit as st
import math
from affine_cipher import CiphreAffine

# Configuration de la page
st.set_page_config(
    page_title="Cryptage Affine",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Titre et description
st.title("Cryptage Affine - Projet Cryptographie")
st.markdown("---")

# Sidebar pour les paramètres
with st.sidebar:
    st.header("Configuration")
    
    # Sélection du mode
    mode = st.radio(
        "Choisir l'opération :",
        ["Chiffrer", "Dechiffrer", "A propos"],
        key="mode_select"
    )
    
    st.markdown("---")
    
    # Section clés
    st.subheader("Cles de chiffrement")
    
    # Obtenir les clés valides
    cles_valides = CiphreAffine.lister_cles_valides()
    
    # Sélection de 'a'
    a = st.selectbox(
        "Clé multiplicative (a) :",
        cles_valides,
        index=cles_valides.index(5) if 5 in cles_valides else 0,
        help="Doit être coprime avec 26"
    )
    
    # Sélection de 'b'
    b = st.slider(
        "Clé additive (b) :",
        min_value=0,
        max_value=25,
        value=8,
        help="Valeur entre 0 et 25"
    )
    
    st.info(f"**Cles selectionnees:** a={a}, b={b}")

# Contenu principal
if mode == "Chiffrer":
    st.header("Chiffrement Affine")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Entrée")
        texte_original = st.text_area(
            "Texte à chiffrer :",
            placeholder="Entrez le texte à chiffrer...",
            height=150,
            key="texte_chiffrer"
        )
        
        conserver_format = st.checkbox(
            "Conserver les espaces et la ponctuation",
            value=True,
            help="Si non coché, seules les lettres sont conservées"
        )
    
    with col2:
        st.subheader("Résultat")
        
        if texte_original:
            try:
                # Créer l'instance du chiffre
                cipher = CiphreAffine(a, b)
                texte_chiffre = cipher.chiffrer(texte_original, conserver_format)
                
                # Afficher le résultat
                st.text_area(
                    "Texte chiffré :",
                    value=texte_chiffre,
                    height=150,
                    disabled=True,
                    key="texte_chiffre_output"
                )
                
                # Copier le résultat
                st.write("Cliquez sur le bouton pour copier :")
                col_copy, _ = st.columns(2)
                with col_copy:
                    if st.button("Copier le texte chiffre", key="copy_chiffre"):
                        st.success("Copie dans le presse-papiers!")
                
            except ValueError as e:
                st.error(f"Erreur : {str(e)}")
        else:
            st.info("Entrez un texte a chiffrer")
    
    # Afficher le détail du calcul
    if texte_original:
        st.markdown("---")
        st.subheader("Detail du chiffrement")
        
        try:
            cipher = CiphreAffine(a, b)
            
            # Tableau de conversion
            st.write("**Conversion caractère par caractère :**")
            
            detail_data = []
            for i, char in enumerate(texte_original[:20]):  # Limiter à 20 caractères
                if char.isalpha():
                    index_original = ord(char.upper()) - ord('A')
                    # Formule : C(x) = (a*x + b) mod 26
                    index_chiffre = (a * index_original + b) % 26
                    char_chiffre = chr(index_chiffre + ord('A'))
                    
                    detail_data.append({
                        "Caractère": char,
                        "Index original (x)": index_original,
                        "Calcul": f"({a}×{index_original}+{b}) mod 26",
                        "Index chiffré": index_chiffre,
                        "Caractère chiffré": char_chiffre
                    })
            
            if detail_data:
                st.dataframe(detail_data, use_container_width=True)
            
            # Afficher les informations des clés
            st.write("**Informations sur les cles :**")
            info_cles = cipher.obtenir_info_cles()
            col_info1, col_info2, col_info3, col_info4 = st.columns(4)
            
            col_info1.metric("a (multiplicatif)", info_cles["a"])
            col_info2.metric("b (additif)", info_cles["b"])
            col_info3.metric("a-inverse", info_cles["a_inverse"])
            col_info4.metric("pgcd(a, 26)", info_cles["pgcd(a, 26)"])
            
        except ValueError as e:
            st.error(f"Erreur : {str(e)}")

elif mode == "Dechiffrer":
    st.header("Dechiffrement Affine")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Entrée")
        texte_chiffre = st.text_area(
            "Texte à déchiffrer :",
            placeholder="Entrez le texte à déchiffrer...",
            height=150,
            key="texte_dechiffrer"
        )
        
        conserver_format_d = st.checkbox(
            "Conserver les espaces et la ponctuation",
            value=True,
            help="Si non coché, seules les lettres sont conservées",
            key="conserver_format_d"
        )
    
    with col2:
        st.subheader("Résultat")
        
        if texte_chiffre:
            try:
                # Créer l'instance du chiffre
                cipher = CiphreAffine(a, b)
                texte_dechiffre = cipher.dechiffrer(texte_chiffre, conserver_format_d)
                
                # Afficher le résultat
                st.text_area(
                    "Texte déchiffré :",
                    value=texte_dechiffre,
                    height=150,
                    disabled=True,
                    key="texte_dechiffre_output"
                )
                
                # Copier le résultat
                col_copy, _ = st.columns(2)
                with col_copy:
                    if st.button("Copier le texte dechiffre", key="copy_dechiffre"):
                        st.success("Copie dans le presse-papiers!")
                
            except ValueError as e:
                st.error(f"Erreur : {str(e)}")
        else:
            st.info("Entrez un texte a dechiffrer")
    
    # Afficher le détail du calcul
    if texte_chiffre:
        st.markdown("---")
        st.subheader("Detail du dechiffrement")
        
        try:
            cipher = CiphreAffine(a, b)
            
            # Tableau de conversion
            st.write("**Conversion caractère par caractère :**")
            
            detail_data = []
            for i, char in enumerate(texte_chiffre[:20]):  # Limiter à 20 caractères
                if char.isalpha():
                    index_chiffre = ord(char.upper()) - ord('A')
                    # Formule inverse : x = a⁻¹ × (y - b) mod 26
                    a_inv = cipher.a_inverse
                    index_original = (a_inv * (index_chiffre - b)) % 26
                    char_original = chr(index_original + ord('A'))
                    
                    detail_data.append({
                        "Caractère chiffré": char,
                        "Index chiffré (y)": index_chiffre,
                        "Calcul": f"({a_inv}×({index_chiffre}-{b})) mod 26",
                        "Index original": index_original,
                        "Caractère original": char_original
                    })
            
            if detail_data:
                st.dataframe(detail_data, use_container_width=True)
            
            # Afficher les informations des clés
            st.write("**Informations sur les cles :**")
            info_cles = cipher.obtenir_info_cles()
            col_info1, col_info2, col_info3, col_info4 = st.columns(4)
            
            col_info1.metric("a (multiplicatif)", info_cles["a"])
            col_info2.metric("b (additif)", info_cles["b"])
            col_info3.metric("a-inverse", info_cles["a_inverse"])
            col_info4.metric("pgcd(a, 26)", info_cles["pgcd(a, 26)"])
            
        except ValueError as e:
            st.error(f"Erreur : {str(e)}")

else:  # A propos
    st.header("A propos du Cryptage Affine")
    
    with st.expander("Qu'est-ce que le Cryptage Affine?", expanded=True):
        st.markdown("""
        Le **chiffrement affine** est une technique de cryptographie symétrique basée sur une 
        fonction mathématique linéaire. C'est une généralisation du chiffre de César.
        """)
    
    with st.expander("Formule Mathematique"):
        st.markdown("""
        ### Chiffrement :
        $$C(x) = (a \\cdot x + b) \\bmod 26$$
        
        Où :
        - **x** : valeur numérique du caractère (A=0, B=1, ..., Z=25)
        - **a** : clé multiplicative (doit être coprime avec 26)
        - **b** : clé additive (offset)
        - **C(x)** : caractère chiffré
        
        ### Déchiffrement :
        $$x = a^{-1} \\cdot (C(x) - b) \\bmod 26$$
        
        Où **a⁻¹** est l'inverse multiplicatif de **a** modulo 26
        """)
    
    with st.expander("Contraintes sur les cles"):
        st.markdown("""
        1. **Clé multiplicative (a)** : 
           - Doit être coprime avec 26 (pgcd(a, 26) = 1)
           - Valeurs valides : 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25
        
        2. **Clé additive (b)** :
           - Peut être n'importe quelle valeur entre 0 et 25
           - Fonctionne comme le chiffre de César lorsque a=1
        """)
    
    with st.expander("Securite"):
        st.markdown("""
        Le chiffrement affine est **facile a casser** en utilisant :
        - **Attaque par force brute** : Il y a seulement 12 * 26 = 312 cles possibles
        - **Analyse de frequence** : Les motifs linguistiques sont preserves
        
        ATTENTION: Ne pas utiliser pour des donnees sensibles !
        """)
    
    with st.expander("Exemple Complet"):
        st.markdown("""
        **Parametres :** a = 5, b = 8
        
        **Chiffrer "A" :**
        - x = 0 (A est le 1er caractere)
        - C(0) = (5 * 0 + 8) mod 26 = 8
        - Index 8 = "I"
        - Donc A -> I
        
        **Dechiffrer "I" :**
        - y = 8 (I est le 9e caractere)
        - a-inverse = 21 (inverse de 5 mod 26)
        - x = 21 * (8 - 8) mod 26 = 0
        - Index 0 = "A"
        - Donc I -> A
        """)
    
    with st.expander("Cles Valides pour 'a'"):
        cles_valides = CiphreAffine.lister_cles_valides()
        
        # Créer un tableau avec les inverses
        tableau_cles = []
        for a_val in cles_valides:
            cipher_temp = CiphreAffine(a_val, 0)
            tableau_cles.append({
                "a": a_val,
                "a-inverse (inverse mod 26)": cipher_temp.a_inverse,
                "pgcd(a, 26)": math.gcd(a_val, 26)
            })
        
        st.dataframe(tableau_cles, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p><strong>Projet Cryptographie - Module de Sécurité</strong></p>
    <p>Master SIE - Semestre 3</p>
</div>
""", unsafe_allow_html=True)
