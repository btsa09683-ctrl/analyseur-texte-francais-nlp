# Analyseur Thématique de Textes Littéraires Français (NLP)

Ce projet en **Python** est un outil de traitement automatique du langage naturel (**NLP**) conçu pour analyser des extraits littéraires francophones et en extraire automatiquement le thème principal.

## 🎯 Objectifs du projet
- Nettoyer et normaliser des textes littéraires en français (suppression de la ponctuation et mise en minuscules).
- Filtrer les mots vides (*Stop Words*) pour ne conserver que le vocabulaire porteur de sens.
- Calculer la fréquence d'apparition des mots-clés à l'aide de dictionnaires Python.
- Identifier automatiquement le mot-clé le plus fréquent (thème central du texte).

## 🛠️ Technologies utilisées
- **Langage :** Python 3
- **Concepts NLP :** Tokenisation, nettoyage de texte, filtrage des *Stop Words*, analyse fréquentielle.

## 🚀 Exemple d'utilisation
```python
paragraphe = """
La littérature africaine francophone donne une voix puissante à la mémoire et à l'histoire. 
À travers la littérature, les écrivains explorent l'identité, la liberté et l'avenir de la jeunesse. 
Cette littérature reste un pont vivant entre les cultures.
"""

trouver_theme_principal(paragraphe)
# Résultat : Thème principal : 'littérature' (apparaît 3 fois)
```

## 👩‍💻 Auteure
**Mabroukatou Ba**  
Étudiante en 2ème année à l'Institut de Français pour les Étudiants Étrangers (**IFE - UCAD**), Dakar.  
*Passionnée par la convergence entre la littérature francophone et l'Intelligence Artificielle.*
