# 🕵️ UNDERCOVER — Projet NSI

Le jeu d'ambiance **Undercover**, codé en Python avec une interface **Tkinter**, dans un notebook Jupyter.
On joue à plusieurs sur un seul ordinateur, qu'on se passe de main en main.

![Écran des paramètres](images/parametres.png)

## ▶️ Lancer le jeu

1. Télécharger le fichier **`Undercover.ipynb`**.
2. L'ouvrir dans **Jupyter Notebook** ou **JupyterLab**, en local (par exemple avec Anaconda).
3. Exécuter toutes les cellules (*Run All*) : une fenêtre s'ouvre.

> ⚠️ Le jeu ouvre une **fenêtre externe** : il ne marche pas sur Google Colab, il faut le lancer sur son ordinateur.

## 📜 Les règles

- Les **Civils** reçoivent tous le même mot secret.
- Les **Undercover** reçoivent un mot proche mais différent (ex. *Café* / *Thé*).
- **Mr White** ne reçoit aucun mot : il doit bluffer.
- À chaque tour, chacun donne **un indice** sur son mot. Ensuite, la table vote pour éliminer quelqu'un.
- Si **Mr White** est éliminé, il peut essayer de deviner le mot des Civils : s'il trouve, il gagne seul.

**Fin de partie :** les **Civils** gagnent quand tous les imposteurs sont éliminés. Les **imposteurs** gagnent s'il ne reste plus qu'un seul Civil.

| Le mot secret | Le tour de jeu |
|---|---|
| ![Mot secret](images/mot_secret.png) | ![Tour](images/tour.png) |

## 🌀 Mode Chaos

La partie commence comme une partie classique. Mais **à la fin de chaque tour, tout le monde reçoit un nouveau mot** : les rôles, eux, ne changent pas.
Par exemple, au tour 1 les Civils ont *Bateau* et l'Undercover *Avion*. Au tour 2, les Civils ont *Château* et l'Undercover *Domaine*.

À la fin, un tableau récapitule les mots de chaque tour :

![Fin d'une partie Chaos](images/fin_chaos.png)

## ⚙️ Les paramètres

| Paramètre | Choix |
|---|---|
| Nombre de joueurs | 3 à 12 |
| Undercover / Mr White | Les Civils doivent rester les plus nombreux |
| Mode de jeu | Classique ou Chaos |
| Difficulté des mots | Tous niveaux, Facile (mots éloignés), Moyen, Difficile (mots presque pareils) |
| Tours d'indices avant un vote | 1 à 5 |
| Vote | À voix haute ou anonyme (chacun vote en secret) |
| Mr White peut parler | N'importe quand, pas en 1er, ou ni en 1er ni en 2e |
| Les Undercover savent qu'ils le sont | Oui / Non |
| Ordre de révélation des mots aléatoire | Oui / Non |
| Révéler le rôle des éliminés | Oui / Non |
| Mr White peut deviner le mot | Oui / Non |
| Catégories | 11 catégories + **mots perso**, qu'on écrit soi-même |

## 🧱 Organisation du code

Tout est dans `Undercover.ipynb`, découpé en cellules expliquées :

| Partie | Rôle |
|---|---|
| `Joueur` | Un joueur : nom, rôle, mot, vivant ou non |
| `BanqueDeMots` | Environ 220 paires de mots, rangées par catégorie et par difficulté (dictionnaire de dictionnaires) |
| Style | Les couleurs, les polices et des fonctions pour créer boutons, titres et cartes |
| `UndercoverApp` | L'interface : une méthode par écran (paramètres, distribution des mots, tour, vote, fin…) |

## 📁 Le dépôt

```
Undercover.ipynb        ← le jeu (version finale)
images/                 ← captures d'écran pour ce README
anciennes_versions/     ← nos brouillons et premières versions
```
