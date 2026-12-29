"""Cotes communes du clavier Fondation v2, en millimètres. Un seul endroit à changer.

Repère de la carte, vu par l'utilisateur : x vers la droite, u vers le haut de la pente.
"""
ANGLE = 25.0            # inclinaison, degrés (demande : 20 à 30)

# Carte
CARTE_L, CARTE_H, CARTE_E = 146.0, 64.0, 1.6
CARTE_R = 5.0
PAS = 23.0
COLS = tuple(15.5 + PAS * i for i in range(6))
RANGS = (19.0, 46.0)    # commandes devant, agents derrière
CAP = 18.0
CADRE, CADRE_R = 20.0, 4.0
VIS = [(5.5, 5.5), (73.0, 5.5), (140.5, 5.5), (5.5, 58.5), (73.0, 58.5), (140.5, 58.5)]
POTEAUX = [(26.4, 24.5), (72.4, 24.5), (118.4, 24.5)]
USB_X = 50.4
MODULE_X = COLS[4]
MODULE_U = 57.3         # centre du module ; le bord de la carte passe juste sous l'antenne
ANTENNE_DEPASSE = 6.1
LED_U = -4.7            # LED sous la fenêtre avant du switch
MOLETTE = (COLS[5], RANGS[1])
BOUTON_D, BOUTON_H = 21.0, 19.0
BOUTON_Z = 8.5          # dessous du bouton au-dessus de la carte, bout de l'axe à 24,5

# (repère, texte, colonne, rang, couleur)
TOUCHES = [
    ("K1", "Accepter", 0, 0, "vert"),
    ("K2", "Continuer", 1, 0, "clair"),
    ("K3", "Dictée", 2, 0, "clair"),
    ("K4", "Chat suivant", 3, 0, "clair"),
    ("K5", "Arrêter", 4, 0, "rouge"),
    ("K6", "Refuser", 5, 0, "rouge"),
    ("A1", "1", 0, 1, "agent"),
    ("A2", "2", 1, 1, "agent"),
    ("A3", "3", 2, 1, "agent"),
    ("A4", "4", 3, 1, "agent"),
]
# bus visible : ligne du haut vers le bas du couloir
BUS = ["A4", "A3", "A2", "A1", "K1", "K2", "K3", "K4", "K5"]
BUS_PAS, BUS_MILIEU = 0.65, 32.5

# Socle
JEU = 0.3
BORD = 3.0
VISIERE = 10.0
APPUI = 2.5
AVANT = 10.0
FOND = 3.0
LEST = (130.0, 16.0, 16.0)   # carré acier étiré de 16, coupé à 130
LEST_Y = 35.3
PATIN_D, PATIN_P = 10.4, 1.0
PATIN_RETRAIT = 7.5
PATIN_ARRIERE = 7.0
INSERT_D, INSERT_P = 4.0, 6.5
