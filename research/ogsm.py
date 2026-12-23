"""Check that no level of the five OGSMs is missing, then write OGSM.md.

Chain: Objective > Goals > Moteurs (drivers) > Strategies > Measures.
Moteurs and Strategies come from data/moteurs.jsonl and data/strategies.jsonl; the rest is below.
Usage, from the repo root: python3 research/ogsm.py
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    return [json.loads(l) for l in open(HERE / "data" / name, encoding="utf-8") if l.strip()]


moteurs, strategies, levers, ranking = (load(n) for n in ("moteurs.jsonl", "strategies.jsonl", "leviers.jsonl", "classement.jsonl"))

PAGE = {
    1: {
        "nom": "Santé", "ecart": "70,0 → 70,8 ans", "faible": "Rien n'est mesuré sur les années de vie en bonne santé elles-mêmes", "O": "la progression de l'espérance de vie en bonne santé",
        "G": [
            ("Principal : vivre plus d'années en bonne santé", "70,0 ans (2023)", "70,8 ans (monde)"),
            ("Garde-fou : réduire l'écart entre riches et pauvres", "13,0 ans d'espérance de vie chez les hommes, 8,7 chez les femmes (2020-2024)", "Aucune ; ne pas l'aggraver"),
            ("Garde-fou : moins d'années avec une limitation forte", "Aucun chiffre lu à la naissance : la DREES le publie, le fichier n'a pas pu être ouvert", "Aucune"),
        ],
        "moteurs": "Chaque moteur est pesé en années perdues par an pour 100 000 habitants, par mort précoce ou par vie limitée (France, 2019). Le tabac et l'alcool ne sont pas des moteurs à part : ils agissent à travers les cancers, le cœur, le foie et les accidents. Sur deux points, la France fait nettement moins bien que l'Europe de l'Ouest : le suicide et le cancer du poumon (781 contre 654).",
        "retenir": "Aucune stratégie n'a d'effet **mesuré** sur les années de vie en bonne santé elles-mêmes. Chacune est prouvée sur un moteur.",
        "ecartes": "campagne nationale sur le mal de dos (mesurée en Australie seulement ; soigner par l'exercice est mieux prouvé) ; taxe sur l'alcool (35 100 années par an, mais modèle seul) ; taxe sur les sodas de 2012 et sport à l'école (effet presque nul) ; zones à faibles émissions (résultats partagés).",
        "M": [
            ("Espérance de vie sans incapacité (DREES)", "64,1 ans femmes, 63,7 hommes (2024)", "Chaque année ; ne lire que les tendances longues"),
            ("Espérance de vie en bonne santé (OMS)", "70,0 ans (2023)", "Pour comparer aux autres pays"),
            ("Écart d'espérance de vie entre les 5 % les plus aisés et les 5 % les plus modestes (INSEE)", "13,0 et 8,7 ans", "Irrégulière"),
        ],
    },
    2: {
        "nom": "Pauvreté", "ecart": "18,7 % → 11,7 %", "faible": "Les stratégies 1 à 5 ensemble donnent environ −1,6 point ; il en faut au moins −5,4", "O": "la reduction du taux de la population en dessous du seuil de pauvreté",
        "G": [
            ("Principal : moins de personnes sous un seuil fixe commun", "18,7 % (2023)", "9,9 % (monde)"),
            ("Principal : moins de personnes sous 60 % de la médiane du pays", "18,7 % (2023)", "11,7 % (monde)"),
            ("Garde-fou : moins d'enfants pauvres", "22,8 % (2025)", "10,9 % (Europe)"),
            ("Garde-fou : moins de privations graves", "7,0 % (2025)", "2,0 % (Europe)"),
            ("Garde-fou : moins de pauvreté ou d'exclusion sociale", "20,8 % (2025)", "15,0 % (Europe)"),
        ],
        "moteurs": "Attention à un piège : si le niveau de vie médian monte, le seuil monte, et le taux aussi. Ce n'est pas un moteur à pousser.",
        "retenir": "En additionnant les stratégies 1 à 5, on arrive à environ −1,6 point pour 8 Md€ par an. Il en faudrait −5,4, à l'échelle d'Eurostat. C'est un calcul maison et rien ne garantit que les effets s'ajoutent, mais l'ordre de grandeur est clair : **ces mesures ne suffisent pas, à cette taille.**",
        "ecartes": "nouveau calcul de la prime d'activité en 2025 (mauvais sens : +0,1 point) ; messages d'incitation et lettres réécrites (aucun effet solide) ; baisse de l'impôt sur le revenu (mauvais sens) ; hausse du SMIC (études contradictoires) ; Territoires zéro chômeur (gros effet, mais coût disputé : 11 300 à 28 526 € par emploi) ; versement automatique des pensions alimentaires (existe, effet sur la pauvreté non évalué).",
        "M": [
            ("Taux de pauvreté à 60 % (INSEE)", "15,4 % (2024)", "Chaque année"),
            ("Même taux, pour comparer à l'Europe (Eurostat)", "16,3 % (2025) ; cible équivalente 10,9 %", "Chaque année"),
            ("Taux à seuil constant, ancré en 2008 (Eurostat)", "15,6 % (2025)", "Chaque année"),
        ],
        "note": "*Les taux de départ diffèrent parce que l'INSEE, Eurostat et la Banque mondiale ne comptent pas pareil. Il ne faut jamais passer de l'un à l'autre.*",
    },
    3: {
        "nom": "Pouvoir d'achat", "ecart": "57,2 → 69,1 $ par jour", "faible": "Aucune stratégie prouvée pour l'emploi des seniors, le plus gros moteur", "O": "la progression du pouvoir d'achat local et en relativité internationale",
        "G": [
            ("Principal, relatif : niveau de vie du ménage du milieu, à prix égaux", "57,2 $ par jour (2023)", "69,1 $ (monde)"),
            ("Principal, local : pouvoir d'achat par ménage, corrigé de sa taille", "+0,6 % par an (2005-2025)", "Aucune ; repère : +1,7 % par an de 1985 à 2005"),
            ("Garde-fou : le ménage du milieu y gagne aussi", "26 740 € par an pour une personne seule (2024)", "Aucune"),
            ("Garde-fou : ce qui reste après les dépenses contraintes", "−1,1 % (2025, provisoire, ensemble des ménages)", "Aucune"),
        ],
        "moteurs": "",
        "retenir": "Aucune stratégie n'a d'effet mesuré sur le niveau de vie du ménage du milieu, et **aucune ne donne les +21 %** qu'il faudrait. Le plus gros moteur, l'emploi des seniors, n'a pas de stratégie prouvée.",
        "ecartes": "Scellier (mauvais sens : terrains +8 à +10 %) ; crédit d'impôt recherche (aucun effet détecté dans les grandes entreprises) ; grandes surfaces (prix en baisse, mais données de 1994-1998) ; classes de CP et CE1 dédoublées (petit effet : maths +0,04 à +0,07 écart-type en 6e, rien de durable en français) ; âge légal, IA, éducation (effets sur le PIB seulement simulés).",
        "M": [
            ("Pouvoir d'achat par unité de consommation (INSEE)", "−0,7 % (2025, provisoire)", "Chaque année"),
            ("Pouvoir d'achat arbitrable (INSEE)", "−1,1 % (2025, provisoire)", "Chaque année"),
            ("Niveau de vie médian (INSEE)", "26 740 € par an (2024)", "Chaque année"),
            ("Consommation par habitant à prix égaux, moyenne UE = 100 (Eurostat)", "106 (2024) ; 120 en 2000", "Chaque année"),
            ("Niveau de vie médian à prix égaux (Banque mondiale)", "57,2 $ par jour (2023)", "Pour comparer aux autres pays"),
        ],
    },
    4: {
        "nom": "Espaces verts", "ecart": "73,2 % → 90,8 %", "faible": "Aucune mesure de l'effet sur la distance", "O": "la progression de la proximité des citoyens à des espaces verts",
        "G": [
            ("Principal : vivre à quelques minutes à pied d'un espace vert public", "73,2 % à 400 m d'un espace public ouvert (2020)", "90,8 % (monde)"),
            ("Garde-fou : plus d'arbres autour des logements", "Pas de chiffre national", "Aucune"),
            ("Garde-fou : des espaces de qualité dans les quartiers modestes", "Aucun indicateur officiel", "Aucune"),
        ],
        "moteurs": "La cible mondiale compte aussi les places publiques : on peut l'atteindre sans planter un arbre.",
        "retenir": "C'est l'objectif où la preuve est la plus faible. **Aucun levier trouvé n'a d'effet mesuré sur la distance à un espace vert.** Ces trois stratégies sont les meilleures disponibles, pas des stratégies très bien prouvées.",
        "ecartes": "règles de pleine terre, plan bioclimatique, cours Oasis, Fonds vert (jamais évalués sur la proximité).",
        "M": [
            ("Habitants à moins de 300 m d'un espace vert public, dans 72 grands centres (INSEE)", "52,4 % (2019)", "**Une seule fois** : à refaire"),
            ("Même mesure, espaces d'au moins un demi-hectare", "environ 40 % (2019)", "Une seule fois"),
            ("Habitants à 400 m d'un espace public ouvert (ONU)", "73,2 % (2020)", "Pour comparer aux autres pays"),
        ],
    },
    5: {
        "nom": "Bonheur et vocation", "ecart": "7,1 → 8,3 sur 10 (sens de la vie)", "faible": "Rien de prouvé sur le sens de la vie pour toute la population", "O": "bonheurs des gents par la realisation personnelle / vocation (pas forcement manuelle)",
        "G": [
            ("Principal : trouver du sens à sa vie", "7,1 sur 10 (2013)", "8,3 (Europe)"),
            ("Principal : être satisfait de son travail", "7,1 sur 10 (2023)", "7,9 (Europe)"),
            ("Garde-fou : la note que chacun donne à sa vie", "6,6 sur 10 (2023-2025)", "7,2 (monde)"),
            ("Garde-fou : réduire l'écart entre modestes et aisés", "6,5 contre 7,9 sur 10 (2025)", "Aucune"),
        ],
        "moteurs": "Cinq de ces moteurs sont les briques du sens de la vie : être lié, choisir, savoir faire, aller quelque part, servir. **Cette liste est une déduction, pas un résultat d'étude** ([explication](04-sens-de-la-vie/report.md)). La vocation serait une activité qui réunit les cinq.",
        "retenir": "Une seule stratégie a été mesurée sur le sens de la vie, et seulement chez des malades du cancer. Pour toute la population, **rien n'est prouvé**.",
        "ecartes": "semaine de quatre jours (bons résultats en six mois, mais entreprises volontaires et pas de tirage au sort : à surveiller) ; pleine conscience à l'école et applications de bien-être au travail (aucun effet) ; 35 heures (études contradictoires) ; compte formation, bilan de compétences, apprentissage (jamais évalués sur le bien-être).",
        "M": [
            ("Sens de sa vie (Eurostat)", "7,1 sur 10 (2013)", "**Une seule fois** : le Goal principal n'est pas suivi"),
            ("Satisfaction au travail (Eurostat)", "7,1 sur 10 (2023)", "Irrégulière"),
            ("Satisfaction dans la vie (INSEE)", "7,2 sur 10 (2025)", "Chaque année"),
            ("Satisfaction dans la vie, 10 % les plus modestes et 10 % les plus aisés (INSEE)", "6,5 et 7,9 (2025)", "Chaque année"),
        ],
    },
}

errors = []
known = {l["id"]: l for l in levers}
group = {(r["objectif"], i): r["groupe"] for r in ranking for i in r["entrees"]}
for o, p in PAGE.items():
    ms = [m for m in moteurs if m["objectif"] == o]
    ss = [s for s in strategies if s["objectif"] == o]
    for level, content in (("O", p["O"]), ("G", p["G"]), ("Moteurs", ms), ("S", ss), ("M", p["M"])):
        if not content:
            errors.append(f"objectif {o} : niveau {level} vide")
    for rows, what in ((ms, "moteurs"), (ss, "stratégies")):
        if [r["rang"] for r in rows] != list(range(1, len(rows) + 1)):
            errors.append(f"objectif {o} : rangs des {what} non continus")
    names = {m["moteur"] for m in ms}
    pushed = {n for s in ss for n in s["moteurs"]}
    errors += [f"objectif {o} : moteur inconnu « {n} »" for n in pushed - names]
    for m in ms:
        if not m["source_urls"]:
            errors.append(f"moteur sans source : {m['moteur']}")
        if m["moteur"] not in pushed and not m["trou"]:
            errors.append(f"moteur sans stratégie ni trou expliqué : {m['moteur']}")
    for s in ss:
        errors += [f"{s['strategie']} : champ {k} vide" for k in ("moteurs", "entrees", "prouve", "force_preuve", "limite", "qui", "mesure", "depart") if not s[k]]
        if any(c.isdigit() for c in s["depart"]) and not s["source_depart"]:
            errors.append(f"{s['strategie']} : départ chiffré sans source")
        for i in s["entrees"]:
            if i not in known or o not in known[i]["objectif"]:
                errors.append(f"{s['strategie']} : levier {i} absent pour l'objectif {o}")
            elif not known[i]["source_urls"]:
                errors.append(f"{s['strategie']} : levier {i} sans source")
        if all(group.get((o, i)) in ("sans_effet", "inconnu") for i in s["entrees"]):
            errors.append(f"{s['strategie']} : classée sans effet ou inconnue")
if errors:
    sys.exit("OGSM.md non écrit :\n- " + "\n- ".join(errors))


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(r) + " |" for r in rows]


def links(urls):
    return ", ".join(f"[{n}]({u})" for n, u in enumerate(urls, 1))


out = ["# Les cinq OGSM", "", "Version du 23 décembre 2026.", ""]
out += table(["Niveau", "Question", "Exemple"], [
    ["**O** Objective", "Qu'est-ce qu'on veut ?", "Vivre plus longtemps en bonne santé"],
    ["**G** Goal", "Quel résultat vise-t-on ?", "Le niveau des 5 % de pays les meilleurs"],
    ["**Moteur**", "Qu'est-ce qui fait bouger ce résultat ?", "Les cancers"],
    ["**S** Strategy", "Que peut-on décider pour pousser ce moteur ?", "Augmenter le prix du tabac"],
    ["**M** Measure", "Comment voit-on si ça marche ?", "La part des adultes qui fument chaque jour"],
])
out += ["", "## En une page", ""]
out += table(["Objectif", "Écart à combler", "Moteurs les plus lourds", "Meilleures stratégies", "Le point faible"], [
    [p["nom"], p["ecart"], " ; ".join(m["moteur"] for m in moteurs if m["objectif"] == o and m["rang"] <= 3),
     " ; ".join(f"{s['rang']}. {s['strategie']}" for s in strategies if s["objectif"] == o and s["rang"] <= 3), p["faible"]] for o, p in PAGE.items()])
out += ["", "## Comment lire", "",
    "- **Les moteurs sont rangés** par leur poids sur le Goal quand il est connu. Sinon, l'ordre est un jugement. C'est le cas des espaces verts et du bonheur.",
    "- **Les stratégies sont rangées** par la solidité de la preuve, la taille de l'effet et la proximité au Goal. Cet ordre est un jugement. Il n'existe qu'ici : [`CLASSEMENT.md`](CLASSEMENT.md) montre tous les leviers étudiés, sans autre classement.",
    "- **Pour être retenue, une stratégie doit avoir un effet montré** sur le Goal ou sur un moteur, dans le bon sens, sans étude aussi solide qui dise le contraire. Un modèle seul ne suffit pas. Deux exceptions, signalées : les aides sociales, dont l'INSEE calcule l'effet, et les espaces verts, où rien de mieux n'existe.",
    "- **Preuve forte :** plusieurs essais réunis, ou un grand essai. **Moyenne :** une ou deux mesures, une mesure étrangère, ou un calcul de l'INSEE. **Faible :** un seul petit test, ou une certitude jugée faible par les auteurs.",
    "- **« À créer »** : aucun suivi trouvé. **« À relever »** : le chiffre existe sans doute, il n'a pas été lu.",
    "- « Qui décide » vient des études et reste à vérifier avant de chercher les votes."]
for o, p in PAGE.items():
    ms = [m for m in moteurs if m["objectif"] == o]
    ss = [s for s in strategies if s["objectif"] == o]
    out += ["", f"## {o}. {p['nom']}", "", f"**O.** « {p['O']} »", "", "**G : le résultat visé**", ""]
    out += table(["Goal", "France", "Cible"], [list(g) for g in p["G"]])
    out += ["", "**Moteurs : ce qui fait bouger le Goal**", ""]
    if p["moteurs"]:
        out += [p["moteurs"], ""]
    out += table(["", "Moteur", "Poids ou lien avec le Goal", "Nature du lien", "Stratégie", "Source"], [
        [str(m["rang"]), f"**{m['moteur']}** : {m['definition'][0].lower() + m['definition'][1:]}", m["lien"], m["nature_du_lien"],
         ", ".join(str(s["rang"]) for s in ss if m["moteur"] in s["moteurs"]) or f"**Trou.** {m['trou']}", links(m["source_urls"])] for m in ms])
    out += ["", "**S : les leviers les mieux prouvés**", ""]
    out += table(["", "Stratégie", "Ce qui est prouvé", "Preuve", "Limite", "Qui décide", "Sources"], [
        [str(s["rang"]), f"**{s['strategie']}**", s["prouve"], f"**{s['force_preuve']}.** {s['preuve']}", s["limite"], s["qui"],
         links(list(dict.fromkeys(u for i in s["entrees"] for u in known[i]["source_urls"][:1])))] for s in ss])
    out += ["", f"**À retenir :** {p['retenir']}", "", f"**Écartés :** {p['ecartes']}", "", "**M : comment on voit si ça marche**", ""]
    out += table(["Pour le Goal", "Départ", "Fréquence"], [list(m) for m in p["M"]]) + [""]
    out += table(["Pour la stratégie", "Mesure", "Départ"],
        [[str(s["rang"]), s["mesure"], s["depart"] + (f" ([source]({s['source_depart']}))" if s["source_depart"] else "")] for s in ss])
    if p.get("note"):
        out += ["", p["note"]]
out += ["", "## Là où les stratégies se heurtent", ""]
out += table(["Stratégie", "Aide", "Gêne"], [
    ["Relever les aides au logement", "Pauvreté", "Pouvoir d'achat des autres locataires : les loyers montent"],
    ["Prix du tabac et de l'alcool", "Santé", "Budget des ménages modestes qui continuent d'acheter"],
])
out += ["", "La psychothérapie sert la santé et le bonheur.", "", "## Ce qui reste à l'auteur", "",
    "1. **Une date** par Goal principal. Sans date, un Goal ne peut pas échouer.",
    "2. **Un ordre** entre les cinq objectifs, pour trancher quand ils se heurtent.",
    "3. **Un veto** sur toute stratégie qu'il refuse pour une raison de valeurs : la preuve dit ce qui marche, pas ce qui est juste.", ""]
(HERE / "OGSM.md").write_text("\n".join(out), encoding="utf-8")
print("OGSM.md écrit ;", {o: (sum(m["objectif"] == o for m in moteurs), sum(s["objectif"] == o for s in strategies)) for o in PAGE}, "(moteurs, stratégies)")
