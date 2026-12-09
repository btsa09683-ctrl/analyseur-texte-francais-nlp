# Projet NLP : Analyseur thématique de textes littéraires français
# Auteure : Mabroukatou Ba (IFE - UCAD)

def trouver_theme_principal(texte):
    stop_words = [
        "la", "le", "les", "de", "des", "du", "et", "est", "l", 
        "un", "une", "en", "à", "dans", "pour", "qui", "que", "se", "sur", "cette"
    ]
    
    # 1. Nettoyage de la ponctuation
    for ponctuation in [".", ",", ";", ":", "!", "?", "'", '"']:
        texte = texte.replace(ponctuation, " ")
        
    mots = texte.lower().split()
    
    # 2. Calcul de la fréquence des mots-clés
    frequence = {}
    for mot in mots:
        if mot not in stop_words and len(mot) > 2:
            frequence[mot] = frequence.get(mot, 0) + 1
            
    # 3. Extraction du thème principal
    if frequence:
        mot_principal = max(frequence, key=frequence.get)
        nombre_fois = frequence[mot_principal]
        print("=== Résultat de l'analyse thématique ===")
        print("Mots-clés extraits :", frequence)
        print(f"Thème principal : '{mot_principal}' (apparaît {nombre_fois} fois)")
    else:
        print("Aucun mot-clé significatif trouvé.")

# Exemple d'application sur un extrait littéraire
paragraphe = """
La littérature africaine francophone donne une voix puissante à la mémoire et à l'histoire. 
À travers la littérature, les écrivains explorent l'identité, la liberté et l'avenir de la jeunesse. 
Cette littérature reste un pont vivant entre les cultures.
"""

trouver_theme_principal(paragraphe)
