
# ============================================================
# CHAPITRE 1 — BASES (variables, listes, conditions, boucles)
# ============================================================

'''
#1 — Variables et f-string
prenom = "Alice"
age = 25
taille = 1.75
print(f"Salut, je m'appelle {prenom}, j'ai {age} ans et je mesure {taille}m.")

#2 — Listes
fruits = ["pomme", "banane", "cerise"]
fruits.append("orange")
print(fruits[1])

#3 — Conditions
age_utilisateur = 17
if age_utilisateur >= 18 :
    print("Accès autorisé !")
else:
    print("Accès refusé, tu es trop jeune.")

#4 — Boucle for + liste
prix_ht = [10, 25.5, 40, 100]
for i in range (len(prix_ht)):
    prix_ht[i] = prix_ht[i] * 1.2
print(f"voici la liste avec TVA : {prix_ht}")
'''

# ============================================================
# CHAPITRE 2 — DICTIONNAIRES
# ============================================================

'''
#5 — Parcourir un dictionnaire
stock = {
    "pomme": 10, 
    "banane": 5, 
    "orange": 0
}
for fruit, quantite in stock.items():
    if quantite == 0:
        print(f"Alerte : plus d'orange !")
    else:
        print(f"Il reste {quantite} {fruit}(s).")

#5.5 — Modifier un dictionnaire
comptes = {
    "Alice": 1200,
    "Bob": 450, 
    "Charlie": 20
}
for nom, solde in comptes.items():
    if solde < 100:
        comptes[nom] = solde + 50
print(comptes)

#5.5 bis — Calcul avec deux dictionnaires
prix_unitaire = {
    "pomme": 2,
    "banane": 1.5, 
    "orange": 3
}
panier = {
    "pomme": 3, 
    "banane": 2, 
    "orange": 1
}
L = []
for fruit, quantite in panier.items():
    prix = prix_unitaire[fruit]
    L.append(quantite * prix)
total = 0
for i in range (len(L)):
    total = total + L[i]
print (total)

#5.8 — Compteur de mots
mots = ["pomme", "banane", "pomme", "orange", "banane", "pomme"]
compteur = {}
for i in range (len(mots)):
    if mots[i] in compteur:
        compteur[mots[i]] += 1
    else :
        compteur[mots[i]] = 1
print(compteur)

#5.9 — Recherche dans un dictionnaire
contacts = {
    "Alice": {"tel": "0601", "email": "alice@gmail.com"},
    "Bob": {"tel": "0602", "email": "bob@gmail.com"},
    "Charlie": {"tel": "0603", "email": "charlie@gmail.com"}
}
nom = input("votre nom : ")
if nom in contacts :
    print(contacts[nom])
else :
    print("contact inconnu")

#5.10 — Fusion de dictionnaires
magasin_A = {"pomme": 5, "banane": 10}
magasin_B = {"pomme": 3, "orange": 8}
inventaire_global = magasin_A.copy() 
for fruit, stock_B in magasin_B.items():
    if fruit in inventaire_global:
        inventaire_global[fruit] += stock_B
    else:
        inventaire_global[fruit] = stock_B
print(f"5.1 : {inventaire_global}")

#5.boss — Classement par catégorie
produits = [("pomme", "fruit"), ("carotte", "legume"), ("banane", "fruit"), ("poireau", "legume")]
dict_classement = {}
for nom, categorie in produits:
    if categorie not in dict_classement:
        dict_classement[categorie] = []
    dict_classement[categorie].append(nom)
print(dict_classement)

#5... — Pourcentage des ventes
ventes = {"Alice": 500, "Bob": 300, "Charlie": 200}
tot_Stock = 0
for nom, ChA in ventes.items():
    tot_Stock += ChA
print(tot_Stock)
for nom, ChA in ventes.items():
    pctot = ChA / tot_Stock * 100
    print(f"{nom} a réalisé {pctot} % des ventes")

# Classement joueur
scores = {"Joueur1": 150, "Joueur2": 80, "Joueur3": 200, "Joueur4": 50}
top_joueurs = {}
for joueur, score in scores.items():
    if score >= 100 :
        top_joueurs[joueur] = score
print (top_joueurs)

# Solde
catalogue = {"Chaussures": 80, "T-shirt": 20, "Pantalon": 50, "Pull": 40}
for produit, prix in catalogue.items():
    if prix > 45:
        catalogue[produit] = prix * 0.9
    else :
        catalogue[produit] = prix * 0.95
print (catalogue)

# Dictionnaire imbriqué — valeur totale du stock
stock = {
    "pomme": {"prix": 2, "quantite": 50},
    "banane": {"prix": 1.5, "quantite": 20},
    "orange": {"prix": 3, "quantite": 10}
}
tot = 0
for fruit, dic in stock.items():
    valeur_fruit = dic["prix"] * dic["quantite"]
    tot += valeur_fruit
print(tot)

# Groupement par couleur
couleurs = {"Alice": "Bleu", "Bob": "Rouge", "Charlie": "Bleu", "David": "Vert"}
groupes = {}
for nom, couleur in couleurs.items():
    if couleur in groupes:
        groupes[couleur].append(nom)
    else:
        groupes[couleur] = [nom]
print (groupes)

# Compteur de lettres
phrase = "pamplemousse"
compteur = {}
for lettre in phrase:
    if lettre in compteur:
        compteur[lettre] += 1
    else:
        compteur[lettre] = 1
print(compteur)
'''

# ============================================================
# CHAPITRE 3 — FONCTIONS
# ============================================================

'''
#Exo 1 — Aire d'un rectangle
def aire_rectangle(largeur, hauteur):
    aire = largeur * hauteur
    return aire
print (aire_rectangle(5,5))

#Exo 2 — Valeur par défaut
def saluer(prenom, langue='fr'):
    if langue == 'fr':
        return (f'Bonjour {prenom}')
    if langue == 'en':
        return (f'Hello {prenom}')
    if langue == 'es':
        return (f'Hola {prenom}')
    return ('invalide')
print(saluer('Anna', 'es'))

#Exo 3 — Retour multiple
def stats(liste):
    min = liste[0]
    max = liste[0]
    total = 0
    for i in range (len(liste)):
        if liste[i] < min :
            min = liste[i]
        if liste[i] > max :
            max = liste[i]
        total += liste[i]
    moyenne = total / len(liste)
    return min, max, moyenne
L = [18,25,2,91,73]
print(stats(L))

#Exo 4 — Fonction récursive (factorielle)
def factorielle(n):
    if n != 0:
        if n == 1 :
            return 1
        return n * factorielle(n - 1)
    else :
        return 1
print(factorielle(0))

#Exo 5 — Fonction en paramètre
def appliquer(liste, fonction):
    L2 = []
    for i in range (len(liste)):
        L2.append(fonction(liste[i]))
    return L2

def plusDeux(n):
    n = n + 2
    return n

print(appliquer(L, plusDeux))
'''

# ============================================================
# CHAPITRE 4 — GESTION D'ERREURS (try/except)
# ============================================================

'''
#Exo 1 — Division sécurisée
def diviser(a, b):
    try :
        div = a / b
        return div
    except ZeroDivisionError:
        return('[ERREUR] tas pas honte ? une division par 0 ?')
    except ValueError:
        return("[ERREUR] c'est pas un nombre !")
    except TypeError :
        return("[ERREUR] que des nombres !")
print (diviser('caca',1))

#Exo 2 — Saisie utilisateur
saisi = input('votre entier : ')
ok = False
while ok == False:
    try :
        int(saisi)
        ok = True
    except ValueError:
        saisi = input('un entier : ')
    except KeyError:
        saisi = input('un entier : ')
print(f'votre entier final : {saisi}')

#Exo 3 — Accès dictionnaire sécurisé
contacts = {
    "Alice": {"tel": "0601", "email": "alice@gmail.com"},
    "Bob": {"tel": "0602", "email": "bob@gmail.com"},
    "Charlie": {"tel": "0603", "email": "charlie@gmail.com"}
}
def get_contact(contacts, nom):
    try :
        return contacts[nom]
    except ValueError :
        return False
    except KeyError :
        return False
print(get_contact(contacts, 'Alice'))

#Exo 4 — Lecture de liste sécurisée
def lire_liste(liste, index):
    try :
        return liste[index]
    except IndexError :
        return False
    except KeyError :
        return False
    except ValueError :
        return False
    except TypeError :
        return False
liste = ['ctat',55]
print(lire_liste(liste, 'o'))
'''

# ============================================================
# CHAPITRE 5 — FICHIERS
# ============================================================
'''
# EXO RÉCAP — Gestionnaire de notes scolaires

notes = {
    "Alice": [15, 18, 12],
    "Bob": [10, 8, 14],
    "Charlie": [19, 20, 17]
}

def ajouter_note(dico, eleve, note) :
    try :
        if 0 <= note <=20:
            dico[eleve] += [note]
            return True
    except KeyError:
        return False
    except ValueError:
        return False

ajouter_note(notes, 'Alice', 2)

def moyenne(dico, eleve) :
    try :
        total = 0
        for i in dico[eleve]:
            total += i
        moy = total / len(dico[eleve])
        return moy
    except KeyError :
        return False
    except ValueError :
        return False
    except TypeError :
        return False

print(moyenne(notes, 'Charlie'))

def meilleur_eleve(dico):
    mMoyenne = 0
    for eleve in dico:
        if moyenne(dico, eleve) > mMoyenne :
            mMoyenne = moyenne(dico, eleve)
            mEleve = eleve
    return mEleve

print(meilleur_eleve(notes))

def sauvegarder(dico, fichier):
    with open(fichier, "w") as f:
        for eleve, notes in dico.items():
            f.write(f'{eleve}\n')
            f.write(f'{notes}\n')

sauvegarder(notes, "[chemin d'accès fichiers]")
'''

# ============================================================
# CHAPITRE 6 — list comprehension
# ============================================================
'''
#Exo 1 — Conversion simple

carres = [i*i for i in range (10)]
print(carres)

#Exo 2 — Avec condition

parTrois = [i for i in range(20) if i % 3 == 0 ]
print(parTrois)

#Exo 3 — Sur une liste existante
mots = ["pomme", "banane", "cerise", "orange"]
sixLettres = [mots[i] for i in range (len(mots)) if len(mots[i]) > 6 ]
print(sixLettres)

#Exo 4 — Transformation
phrases = ["bonjour", "comment", "ca va"]
upPhrases = [mot.upper() for mot in phrases]
print (upPhrases)

#Exo 5 — Boss
notes = [12, 7, 18, 9, 15, 3, 16]
puisNotes = [note*2 for note in notes if note >= 10]
print(puisNotes)
'''

# ============================================================
# CHAPITRE 7 — modules & imports
# ============================================================
'''
#Exo 1 — math

import math

def pyhtagore(a, b):
    c = math.sqrt(a**2 + b**2)
    return c

print(pyhtagore(3, 4))

#Exo 2 — random

from random import randrange

def des():
    L = []
    for i in range (5):
        L.append(randrange(1,7))
    return L

print(des())
print(des())

#Exo 3 — datetime

import datetime

date = datetime.date.today()
vDate = date.strftime('%d/%m/%Y')

print(vDate)

#Exo 4 — os

import os

print(os.listdir())
#Exo 5 — Boss (version moi)

import random
from random import randrange


def mdp():
    string = ''
    for i in range (12):
        nmbr = randrange(33, 127)
        string += chr(nmbr)
    return string

print(mdp())

#Exo 5 — Boss (version moi + claude pas gentil)

import string
caracteres = string.ascii_letters + string.digits

def mdp2():
    string = ''
    for i in range (12):
        string += random.choice(caracteres)
    return string

print(mdp2())

'''

# ============================================================
# CHAPITRE 8 — programmation orientée objet
# ============================================================

'''

#Exo 1 — Classe simple

class Voiture :

    def __init__(self, marque, modele):
        self.marque = marque
        self.modele = modele
        self.vitesse = 0
    
    def accelerer(self, n):
        self.vitesse += n

    def freiner(self, n):
        self.vitesse -= n
        if self.vitesse < 0:
            self.vitesse = 0

#Exo 2 — Attribut statique

class Compte :
    banque = "CréditPython"

    def __init__(self, titulaire, solde):
        self.titulaire = titulaire
        self.solde = solde

    def deposer(self, n):
        self.solde += n

    def retirer(self, n):
        self.solde -= n
        if self.solde < 0:
            self.solde = 0

#Exo 3 — Boss

class Eleve:

    def __init__(self, nom, notes = []):
        self.nom = nom
        self.notes = notes

    def ajouterNote(self, n):
        self.notes.append(n)

    def moyenne(self) :
        tot = 0
        for i in self.notes :
            tot += i
        return tot / len(self.notes)
    
    def mention(self):
        mG = self.moyenne()
        if mG < 10:
            return 'Insuffisant'
        elif mG >= 16:
            return 'Très bien'
        elif mG >= 14:
            return 'Bien'
        else:
            return 'Passable'

'''