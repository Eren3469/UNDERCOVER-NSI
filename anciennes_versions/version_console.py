from __future__ import annotations

import os
import random
import sys
import unicodedata
from collections import Counter


# ---------------------------------------------------------------------------
# Banque de mots : chaque tuple contient les deux mots d'une manche.
# Les civils reçoivent le premier mot et les Undercover le second (ou l'inverse, choisi au hasard à chaque partie). Mr White ne reçoit aucun mot.
# ---------------------------------------------------------------------------

MOTS_UNDERCOVER = [
    # Technologie / Numérique
    ("PC", "Console"),
    ("iPhone", "Samsung"),
    ("Clavier", "Souris"),
    ("Wi-Fi", "Bluetooth"),
    ("Netflix", "YouTube"),
    ("Instagram", "TikTok"),
    ("Mail", "SMS"),
    ("Application", "Site web"),
    ("Chargeur", "Batterie externe"),
    ("Casque audio", "Écouteurs"),
    ("Mot de passe", "Code PIN"),
    ("Robot", "Intelligence artificielle"),
    ("Imprimante", "Scanner"),
    ("Disque dur", "Clé USB"),
    ("Ipad", "Macbook"),

    # Nourriture / Boissons
    ("Café", "Thé"),
    ("Pizza", "Tacos"),
    ("Burger", "Hot-dog"),
    ("Crêpe", "Gaufre"),
    ("Croissant", "Pain au chocolat"),
    ("Beurre", "Margarine"),
    ("Sucre", "Miel"),
    ("Sel", "Poivre"),
    ("Ketchup", "Mayonnaise"),
    ("Vin", "Champagne"),
    ("Bière", "Cidre"),
    ("Chocolat noir", "Chocolat au lait"),
    ("Glace", "Sorbet"),
    ("Pomme", "Poire"),
    ("Frite", "Chips"),
    ("Pâtes", "Riz"),
    ("Fromage", "Yaourt"),
    ("Sushi", "Maki"),
    ("Baguette", "Pain de mie"),
    ("Eau plate", "Eau gazeuse"),
    ("Pain au Chocolat", "Chocolatine"),

    # Animaux
    ("Chien", "Loup"),
    ("Chat", "Tigre"),
    ("Cheval", "Âne"),
    ("Abeille", "Guêpe"),
    ("Dauphin", "Requin"),
    ("Pingouin", "Manchot"),
    ("Aigle", "Faucon"),
    ("Crocodile", "Alligator"),
    ("Tortue", "Escargot"),
    ("Lapin", "Lièvre"),
    ("Grenouille", "Crapaud"),
    ("Papillon", "Libellule"),
    ("Serpent", "Lézard"),
    ("Ours", "Panda"),
    ("Mouton", "Chèvre"),

    # Transports / Voyages
    ("Avion", "Hélicoptère"),
    ("Train", "Métro"),
    ("Voiture", "Moto"),
    ("Vélo", "Trottinette"),
    ("Bateau", "Sous-marin"),
    ("Bus", "Tramway"),
    ("Taxi", "Uber"),
    ("Valise", "Sac à dos"),
    ("Passeport", "Carte d'identité"),
    ("Hôtel", "Camping"),
    ("Plage", "Piscine"),
    ("Montagne", "Forêt"),
    ("Autoroute", "Nationale"),
    ("Gare", "Aéroport"),
    ("Boussole", "GPS"),

    # Maison / Objets du quotidien
    ("Chaise", "Fauteuil"),
    ("Canapé", "Lit"),
    ("Couette", "Couverture"),
    ("Oreiller", "Coussin"),
    ("Four", "Micro-ondes"),
    ("Frigo", "Congélateur"),
    ("Balai", "Aspirateur"),
    ("Savon", "Gel douche"),
    ("Shampoing", "Après-shampoing"),
    ("Brosse à dents", "Dentifrice"),
    ("Serviette", "Peignoir"),
    ("Miroir", "Vitre"),
    ("Lampe", "Bougie"),
    ("Rideau", "Volet"),
    ("Clé", "Cadenas"),

    # Vêtements / Accessoires
    ("Pull", "Sweat"),
    ("Jean", "Jogging"),
    ("T-shirt", "Chemise"),
    ("Manteau", "Veste"),
    ("Baskets", "Chaussures de ville"),
    ("Chaussettes", "Collants"),
    ("Bonnet", "Casquette"),
    ("Écharpe", "Foulard"),
    ("Gants", "Moufles"),
    ("Lunettes de vue", "Lunettes de soleil"),
    ("Montre", "Bracelet"),
    ("Bague", "Collier"),
    ("Ceinture", "Bretelles"),
    ("Pyjama", "Robe de chambre"),
    ("Maillot de bain", "Sous-vêtement"),
    ("String", "Bikini"),

    # Sport / Loisirs
    ("Football", "Rugby"),
    ("Tennis", "Badminton"),
    ("Ski", "Snowboard"),
    ("Natation", "Plongée"),
    ("Boxe", "Karaté"),
    ("Course à pied", "Marche rapide"),
    ("Guitare", "Ukulélé"),
    ("Piano", "Synthétiseur"),
    ("Cinéma", "Théâtre"),
    ("Livre", "Bande dessinée"),
    ("Peinture", "Dessin"),
    ("Échecs", "Bombe thermonucléaire"),
    ("Jeu de société", "Jeu de cartes"),
    ("Concert", "Festival"),
    ("Musée", "Bibliothèque"),

    # Métiers / Lieux
    ("Médecin", "Infirmier"),
    ("Policier", "Gendarme"),
    ("Pompier", "Secouriste"),
    ("Professeur", "Formateur"),
    ("Avocat", "Juge"),
    ("Boulanger", "Pâtissier"),
    ("Coiffeur", "Barbier"),
    ("Acteur", "Chanteur"),
    ("École", "Université"),
    ("Hôpital", "Pharmacie"),
    ("Restaurant", "Fast-food"),
    ("Supermarché", "Épicerie"),
    ("Banque", "Poste"),
    ("Mairie", "Préfecture"),
    ("Prison", "Commissariat"),

    # Nature / Espace
    ("Soleil", "Lune"),
    ("Étoile", "Planète"),
    ("Pluie", "Neige"),
    ("Orage", "Tempête"),
    ("Rivière", "Fleuve"),
    ("Lac", "Mer"),
    ("Île", "Presqu'île"),
    ("Désert", "Jungle"),
    ("Volcan", "Geyser"),
    ("Arbre", "Buisson"),
    ("Fleur", "Plante"),
    ("Sable", "Terre"),
    ("Feu", "Fumée"),
    ("Printemps", "Été"),
    ("Automne", "Hiver"),

    # Concepts, Fêtes et Culture
    ("Noël", "Nouvel An"),
    ("Anniversaire", "Mariage"),
    ("Halloween", "Carnaval"),
    ("Rêve", "Cauchemar"),
    ("Mensonge", "Secret"),
    ("Vampire", "Loup-garou"),
    ("Fantôme", "Zombie"),
    ("Roi", "Empereur"),
    ("Pirate", "Viking"),
    ("Magicien", "Sorcier"),
    ("Tortues ninja", "Ninjago"),
    ("67", "Brainrot"),
    ("Jeton d'accès à la boutique pirate", "Passe de combat"),
    ("Thèse", "Antithèse"),

    # Personnalités
    ("Tom Pearl", "Dégustation culinaire"),
    ("Teddy Riner", "Raphaël Glucksmann"),
    ("Mike Maignan", "Mike Wazowski"),
    ("Gilbert Montagné", "Ray Charles"),
    ("Mr Beast", "Ishowspeed"),
    ("John Pork", "Peppa Pig"),
    ("Donald Trump", "Le Lorax"),
    ("Homard", "Omar"),
    ("Ange", "Démon"),
    ("Tom Holland", "Tobey Maguire"),
    ("Andrew Garfield", "Garfield"),
    ("Kanye West", "Beyoncé"),
    ("Robert Pattinson", "Daniel Craig"),
]


ROLE_CIVIL = "Civil"
ROLE_UNDERCOVER = "Undercover"
ROLE_MR_WHITE = "Mr White"


class Joueur:
    """Représente un joueur et ses informations privées."""

    def __init__(self, nom: str):
        self.nom = nom.strip()
        self.role: str | None = None
        self.mot: str | None = None
        self.vivant = True

    def attribuer_role(self, role: str, mot: str | None = None) -> None:
        self.role = role
        self.mot = mot

    def eliminer(self) -> None:
        self.vivant = False

    def __repr__(self) -> str:
        etat = "vivant" if self.vivant else "éliminé"
        return f"Joueur({self.nom!r}, {etat})"


class PartieUndercover:
    """Gère une partie complète d'Undercover dans le terminal."""

    def __init__(self, joueurs: list[Joueur], nb_undercover: int, nb_mr_white: int):
        self.joueurs = joueurs
        self.nb_undercover = nb_undercover
        self.nb_mr_white = nb_mr_white
        self.mot_civil: str | None = None
        self.mot_undercover: str | None = None
        self.numero_tour = 0

    @property
    def joueurs_vivants(self) -> list[Joueur]:
        return [joueur for joueur in self.joueurs if joueur.vivant]

    def preparer(self) -> None:
        """Choisit les mots et distribue les rôles sans doublon."""
        mot_a, mot_b = random.choice(MOTS_UNDERCOVER)
        if random.choice((True, False)):
            mot_a, mot_b = mot_b, mot_a

        self.mot_civil = mot_a
        self.mot_undercover = mot_b

        roles = (
            [ROLE_UNDERCOVER] * self.nb_undercover
            + [ROLE_MR_WHITE] * self.nb_mr_white
            + [ROLE_CIVIL] * (len(self.joueurs) - self.nb_undercover - self.nb_mr_white)
        )
        random.shuffle(roles)

        for joueur, role in zip(self.joueurs, roles):
            if role == ROLE_CIVIL:
                joueur.attribuer_role(role, self.mot_civil)
            elif role == ROLE_UNDERCOVER:
                joueur.attribuer_role(role, self.mot_undercover)
            else:
                joueur.attribuer_role(role, None)

    def distribuer_roles(self) -> None:
        """Montre les informations privées joueur par joueur."""
        for joueur in self.joueurs:
            effacer_ecran()
            print("╔══════════════════════════════════════╗")
            print("║          DISTRIBUTION DES RÔLES       ║")
            print("╚══════════════════════════════════════╝\n")
            print(f"Passe l'écran à {joueur.nom}.")
            input("Appuie sur Entrée quand cette personne est prête...")
            effacer_ecran()
            print(f"C'est ton tour, {joueur.nom} !\n")
            print(f"Ton rôle : {joueur.role}")
            if joueur.role == ROLE_MR_WHITE:
                print("Tu n'as reçu aucun mot. Essaie de deviner celui des civils !")
            else:
                print(f"Ton mot : {joueur.mot}")
            input("Mémorise ton information, puis appuie sur Entrée pour la cacher...")
        effacer_ecran()
        print("Tous les rôles ont été distribués. La partie commence !")
        input("Appuie sur Entrée pour continuer...")

    def afficher_joueurs(self) -> None:
        print("\nJoueurs encore en jeu :")
        for joueur in self.joueurs_vivants:
            print(f"  • {joueur.nom}")
        print()

    def tour_de_parole(self) -> None:
        """Chaque joueur donne oralement un indice, sans afficher son mot."""
        print(f"\n========== TOUR {self.numero_tour} : INDICES ==========")
        print("À tour de rôle, chaque joueur vivant donne un indice sur son mot.")
        print("Ne prononcez pas directement le mot !\n")
        for joueur in self.joueurs_vivants:
            input(f"C'est au tour de {joueur.nom}. Appuie sur Entrée quand son indice est donné...")
        print("\nFin des indices.")
        input("Lancez la discussion, puis appuyez sur Entrée pour passer au vote...")

    def demander_vote(self, votant: Joueur, candidats: list[Joueur], numero_vote: int) -> Joueur:
        """Recueille le vote d'une personne sans afficher son choix aux suivantes."""
        effacer_ecran()
        print(f"VOTE {numero_vote} — {votant.nom}\n")
        print("Choisis la personne que tu souhaites éliminer :")
        for index, candidat in enumerate(candidats, start=1):
            print(f"  {index}. {candidat.nom}")
        choix = demander_entier("Ton choix : ", 1, len(candidats))
        cible = candidats[choix - 1]
        effacer_ecran()
        print("Vote enregistré.")
        input("Passe l'écran au joueur suivant et appuie sur Entrée...")
        return cible

    def organiser_vote(self) -> Joueur | None:
        """Vote secret, puis second tour en cas d'égalité."""
        votants = self.joueurs_vivants[:]
        if len(votants) < 2:
            return None

        scores: Counter[Joueur] = Counter()
        for index, votant in enumerate(votants, start=1):
            candidats = [j for j in self.joueurs_vivants if j is not votant]
            cible = self.demander_vote(votant, candidats, index)
            scores[cible] += 1

        return self.resoudre_votes(scores, numero_vote=1)

    def resoudre_votes(self, scores: Counter[Joueur], numero_vote: int) -> Joueur | None:
        maximum = max(scores.values())
        egalite = [joueur for joueur, score in scores.items() if score == maximum]

        if len(egalite) == 1:
            return egalite[0]

        print("Égalité entre : " + ", ".join(j.nom for j in egalite))
        if numero_vote == 2:
            print("Deuxième égalité : le jeu départage au hasard entre les personnes à égalité.")
            return random.choice(egalite)

        input("Appuie sur Entrée pour lancer le deuxième tour de vote...")
        scores_second_tour: Counter[Joueur] = Counter()
        votants = self.joueurs_vivants[:]
        for index, votant in enumerate(votants, start=1):
            cible = self.demander_vote(votant, egalite, index)
            scores_second_tour[cible] += 1

        return self.resoudre_votes(scores_second_tour, numero_vote=2)

    @staticmethod
    def normaliser_mot(mot: str) -> str:
        texte = unicodedata.normalize("NFKD", mot.strip().casefold())
        return "".join(caractere for caractere in texte if not unicodedata.combining(caractere))

    def eliminer_joueur(self, joueur: Joueur) -> str | None:
        """Élimine un joueur. Retourne ROLE_MR_WHITE s'il a deviné le mot."""
        joueur.eliminer()
        print(f"\n{joueur.nom} a été éliminé !")
        print(f"Son rôle était : {joueur.role}")

        if joueur.role == ROLE_MR_WHITE:
            print("\nMr White a une dernière chance : deviner le mot des civils.")
            proposition = input("Quel était le mot ? ")
            if self.normaliser_mot(proposition) == self.normaliser_mot(self.mot_civil or ""):
                print("\nBonne réponse ! Mr White remporte la partie !")
                return ROLE_MR_WHITE
            print(f"Raté ! Le mot des civils était : {self.mot_civil}")
        elif joueur.role == ROLE_UNDERCOVER:
            print(f"Son mot était : {joueur.mot}")
        else:
            print(f"Son mot était : {joueur.mot}")
        return None

    def verifier_victoire(self) -> str | None:
        """Renvoie le camp gagnant si la partie est terminée."""
        vivants = self.joueurs_vivants
        nb_civils = sum(j.role == ROLE_CIVIL for j in vivants)
        nb_undercover = sum(j.role == ROLE_UNDERCOVER for j in vivants)
        nb_mr_white = sum(j.role == ROLE_MR_WHITE for j in vivants)

        if nb_undercover == 0 and nb_mr_white == 0:
            return ROLE_CIVIL
        if nb_undercover > 0 and nb_undercover >= nb_civils:
            return ROLE_UNDERCOVER
        if len(vivants) == 1 and nb_mr_white == 1:
            return ROLE_MR_WHITE
        if nb_civils == 0:
            if nb_undercover > 0:
                return ROLE_UNDERCOVER
            if nb_mr_white > 0:
                return ROLE_MR_WHITE
        return None

    def afficher_victoire(self, gagnant: str) -> None:
        print("\n╔══════════════════════════════════════╗")
        print("║             FIN DE PARTIE            ║")
        print("╚══════════════════════════════════════╝")
        if gagnant == ROLE_CIVIL:
            print("🎉 Les civils ont gagné ! Tous les imposteurs ont été éliminés.")
        elif gagnant == ROLE_UNDERCOVER:
            print("🕵️ Les Undercover ont gagné ! Ils sont assez nombreux pour prendre le dessus.")
        else:
            print("🤍 Mr White a gagné !")
        print(f"\nMot des civils : {self.mot_civil}")
        print(f"Mot des Undercover : {self.mot_undercover}")
        print("\nRécapitulatif des rôles :")
        for joueur in self.joueurs:
            etat = "encore en jeu" if joueur.vivant else "éliminé"
            print(f"  • {joueur.nom} : {joueur.role} ({etat})")

    def jouer(self) -> None:
        self.preparer()
        self.distribuer_roles()

        while True:
            gagnant = self.verifier_victoire()
            if gagnant:
                self.afficher_victoire(gagnant)
                return

            self.numero_tour += 1
            effacer_ecran()
            print(f"========== MANCHE {self.numero_tour} ==========")
            self.afficher_joueurs()
            self.tour_de_parole()

            effacer_ecran()
            print("========== VOTE ==========")
            elimine = self.organiser_vote()
            if elimine is None:
                print("Aucun vote n'a pu être organisé.")
                return

            effacer_ecran()
            gagnant_immediat = self.eliminer_joueur(elimine)
            if gagnant_immediat:
                self.afficher_victoire(gagnant_immediat)
                return
            input("Appuie sur Entrée pour commencer la manche suivante...")


def effacer_ecran() -> None:
    """Efface l'écran dans un terminal ou une cellule Jupyter."""
    try:
        from IPython.display import clear_output
        if "ipykernel" in sys.modules:
            clear_output(wait=False)
            return
    except ImportError:
        pass

    os.system("cls" if os.name == "nt" else "clear")


def demander_entier(message: str, minimum: int, maximum: int, defaut: int | None = None) -> int:
    while True:
        suffixe = f" [{defaut}]" if defaut is not None else ""
        reponse = input(f"{message}{suffixe} : ").strip()
        if not reponse and defaut is not None:
            return defaut
        try:
            valeur = int(reponse)
        except ValueError:
            print("Entre un nombre entier.")
            continue
        if minimum <= valeur <= maximum:
            return valeur
        print(f"Choisis un nombre entre {minimum} et {maximum}.")


def creer_joueurs() -> list[Joueur]:
    print("╔══════════════════════════════════════╗")
    print("║           UNDERCOVER PYTHON           ║")
    print("╚══════════════════════════════════════╝\n")

    nb_joueurs = demander_entier("Combien de joueurs participent ?", 3, 20)
    joueurs: list[Joueur] = []
    noms_deja_saisis: set[str] = set()

    for index in range(1, nb_joueurs + 1):
        while True:
            nom = input(f"Nom du joueur {index} : ").strip()
            if not nom:
                print("Le nom ne peut pas être vide.")
                continue
            if nom.casefold() in noms_deja_saisis:
                print("Ce nom est déjà utilisé. Choisis un nom différent.")
                continue
            noms_deja_saisis.add(nom.casefold())
            joueurs.append(Joueur(nom))
            break

    return joueurs


def configurer_roles(nb_joueurs: int) -> tuple[int, int]:
    print("\n--- Configuration des rôles ---")
    defaut_mr_white = 1 if nb_joueurs >= 5 else 0
    nb_mr_white = demander_entier(
        "Nombre de Mr White", 0, min(2, nb_joueurs - 3), defaut_mr_white
    )

    maximum_undercover = nb_joueurs - nb_mr_white - 2  # garder au moins 2 civils
    defaut_undercover = min(2 if nb_joueurs >= 8 else 1, maximum_undercover)
    nb_undercover = demander_entier(
        "Nombre d'Undercover", 1, maximum_undercover, defaut_undercover
    )
    return nb_undercover, nb_mr_white


def main() -> None:
    while True:
        effacer_ecran()
        joueurs = creer_joueurs()
        nb_undercover, nb_mr_white = configurer_roles(len(joueurs))

        partie = PartieUndercover(joueurs, nb_undercover, nb_mr_white)
        partie.jouer()

        rejouer = input("\nVoulez-vous lancer une nouvelle partie ? (o/n) : ").strip().casefold()
        if rejouer not in {"o", "oui", "y", "yes"}:
            print("\nMerci d'avoir joué à Undercover ! À bientôt 👋")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nPartie interrompue. À bientôt !")
