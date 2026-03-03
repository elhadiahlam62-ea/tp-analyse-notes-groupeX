
# DONNEES FOURNIES

donnees = [
    ("Sara", "Math", 12, "G1"),
    ("Sara", "Info", 14, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Adam", "Chimie", 18, "G1"),
    ("Sara", "Math", 11, "G1"),
    ("Bouchra", "Info", "abc", "G2"),
    ("", "Math", 10, "G1"),
    ("Yassine", "Info", 22, "G2"),
    ("Ahmed", "Info", 13, "G2"),
    ("Adam", "Math", None, "G1"),
    ("Sara", "Chimie", 16, "G1"),
    ("Adam", "Info", 7, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Hana", "Physique", 15, "G3"),
    ("Hana", "Math", 8, "G3"),
]

# PARTIE 1 : VALIDATION


def valider(enregistrement):
    nom, matiere, note, groupe = enregistrement

    if not nom:
        return False, "Nom vide"
    if not matiere:
        return False, "Matière vide"
    if not groupe:
        return False, "Groupe vide"

    if not isinstance(note, (int, float)):
        return False, "Note non numérique"

    if note < 0 or note > 20:
        return False, "Note hors intervalle [0,20]"

    return True, ""


valides = []
erreurs = []
doublons_exact = set()
vus = set()

for enregistrement in donnees:

    if enregistrement in vus:
        doublons_exact.add(enregistrement)
    else:
        vus.add(enregistrement)

    ok, raison = valider(enregistrement)

    if ok:
        nom, matiere, note, groupe = enregistrement
        valides.append((nom, matiere, float(note), groupe))
    else:
        erreurs.append({
            "ligne": enregistrement,
            "raison": raison
        })


# PARTIE 2 : STRUCTURATION

# 1) Ensemble des matières
matieres = set()

# 2) Structure hiérarchique étudiant -> matière -> notes
etudiants = {}

# 3) Regroupement par groupe
groupes = {}

for nom, matiere, note, groupe in valides:

    matieres.add(matiere)

    # Structure étudiant
    if nom not in etudiants:
        etudiants[nom] = {}

    if matiere not in etudiants[nom]:
        etudiants[nom][matiere] = []

    etudiants[nom][matiere].append(note)

    # Structure groupes
    if groupe not in groupes:
        groupes[groupe] = set()

    groupes[groupe].add(nom)

# PARTIE 3 : SOMME RECURSIVE ET MOYENNES

def somme_recursive(liste):
    if len(liste) == 0:
        return 0
    return liste[0] + somme_recursive(liste[1:])

def moyenne(liste):
    if len(liste) == 0:
        return 0
    return somme_recursive(liste) / len(liste)

moyennes_etudiants = {}

for nom in etudiants:

    moyennes_par_matiere = {}
    toutes_notes = []

    for matiere in etudiants[nom]:
        notes = etudiants[nom][matiere]
        moyennes_par_matiere[matiere] = moyenne(notes)
        toutes_notes.extend(notes)

    moyenne_generale = moyenne(toutes_notes)

    moyennes_etudiants[nom] = {
        "moyenne_generale": moyenne_generale,
        "moyennes_par_matiere": moyennes_par_matiere
    }

# PARTIE 4 : ANALYSE AVANCEE

alertes = {
    "notes_dupliquees": [],
    "profil_incomplet": [],
    "groupes_faibles": [],
    "ecarts_importants": []
}

# 1) Plusieurs notes même matière
for nom in etudiants:
    for matiere in etudiants[nom]:
        if len(etudiants[nom][matiere]) > 1:
            alertes["notes_dupliquees"].append((nom, matiere))

# 2) Profil incomplet
nombre_total_matieres = len(matieres)

for nom in etudiants:
    if len(etudiants[nom]) < nombre_total_matieres:
        alertes["profil_incomplet"].append(nom)

# 3) Groupes faibles
SEUIL = 10

for groupe in groupes:
    notes_groupe = []

    for nom in groupes[groupe]:
        for matiere in etudiants[nom]:
            notes_groupe.extend(etudiants[nom][matiere])

    moyenne_groupe = moyenne(notes_groupe)

    if moyenne_groupe < SEUIL:
        alertes["groupes_faibles"].append((groupe, moyenne_groupe))

# 4) Écarts importants
SEUIL_ECART = 10

for nom in etudiants:
    toutes_notes = []

    for matiere in etudiants[nom]:
        toutes_notes.extend(etudiants[nom][matiere])

    if len(toutes_notes) > 0:
        ecart = max(toutes_notes) - min(toutes_notes)

        if ecart >= SEUIL_ECART:
            alertes["ecarts_importants"].append((nom, ecart))


# AFFICHAGE FINAL


print("===== DONNEES VALIDES =====")
print(valides)

print("\n===== ERREURS =====")
print(erreurs)

print("\n===== DOUBLONS EXACTS =====")
print(doublons_exact)

print("\n===== MATIERES =====")
print(matieres)

print("\n===== MOYENNES =====")
print(moyennes_etudiants)

print("\n===== ALERTES =====")
print(alertes)
