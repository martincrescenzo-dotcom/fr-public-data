"""Check data/classement.jsonl against data/leviers.jsonl and write CLASSEMENT.md.

Usage, from the repo root: python3 research/classement.py
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    return [json.loads(l) for l in open(HERE / "data" / name, encoding="utf-8") if l.strip()]


rows, levers = load("classement.jsonl"), load("leviers.jsonl")
ORDER = ["mesure", "simule", "mecanique", "proche", "sans_effet", "inconnu"]
TITLES = {
    "mesure": "Bouge le Goal ou l'une de ses composantes directes : mesuré",
    "simule": "Bouge le Goal ou l'une de ses composantes directes : simulé, pas mesuré",
    "mecanique": "Devrait le bouger par construction, jamais mesuré",
    "proche": "Bouge quelque chose de proche ; l'effet sur le Goal est inconnu",
}
SECTIONS = {
    1: ("Santé", "Aucun levier n'a d'effet **mesuré** sur les années de vie en bonne santé. Les cinq premiers sont simulés en « années de vie corrigées de l'incapacité », une unité proche mais pas identique. Tous portent sur l'alcool, parce que c'est le seul sujet pour lequel un modèle français a été trouvé : leur rang ne prouve pas que l'alcool compte plus que le tabac. Ordre de grandeur, calcul maison et fragile : le premier levier vaudrait environ 0,05 an de vie en bonne santé par personne, pour 0,8 à gagner."),
    2: ("Pauvreté", "Aucun levier n'a d'effet **mesuré** sur le taux de pauvreté français. Il faudrait −5,4 points pour atteindre la cible relative ; le meilleur levier simulé en donne 0,3 pour +5 %. Les effets sont arrondis à 0,1 point : « 0,4 par milliard » veut dire entre 0,3 et 0,45, « 0,1 » entre 0,06 et 0,2."),
    3: ("Pouvoir d'achat", "Les leviers mesurés agissent sur un prix, un loyer ou une paie, jamais sur le niveau de vie médian lui-même. Il faudrait +21 %. Les effets sur le PIB sont classés à part : un PIB plus haut ne dit pas qui en profite."),
    4: ("Espaces verts", "**Aucun levier n'a d'effet mesuré ni simulé sur la distance à un espace vert.** Les quatre premiers sont un raisonnement : ouvrir un lieu près de gens qui n'en ont pas réduit la distance par définition. La cible compte aussi les places publiques."),
    5: ("Bonheur", "Aucun levier n'a d'effet mesuré sur le **sens de la vie**, qui est pourtant le premier Goal. Les six premiers ont été mesurés sur la satisfaction au travail, la satisfaction de vie ou le bien-être."),
}

bad = 0
for o in SECTIONS:
    want = {l["id"] for l in levers if o in l["objectif"]}
    got = {i for r in rows if r["objectif"] == o for i in r["entrees"]}
    if want != got:
        bad = 1
        print(f"objectif {o}: manquants {sorted(want - got)}, en trop {sorted(got - want)}")
if bad:
    sys.exit("classement.jsonl ne couvre pas exactement leviers.jsonl")

count = lambda o, *g: sum(r["objectif"] == o and r["groupe"] in g for r in rows)
out = [
    "# Les leviers, classés par ce qu'ils font au Goal", "",
    "Version du 23 décembre 2026. Chaque levier est jugé sur quatre points : bouge-t-il le Goal lui-même, de combien, à quel coût, avec quelle preuve. Ce qui n'est pas connu est écrit comme tel.", "",
    "**À retenir : peu de leviers ont un effet mesuré ou simulé sur le Goal. Pour la santé, la pauvreté et les espaces verts, aucun n'est mesuré.**", "",
    "| Objectif | Mesuré | Simulé | Par construction | Proche seulement | Sans effet utile, contradictoire ou mauvais sens | Inconnu |", "|---|---|---|---|---|---|---|",
]
for o, (name, _) in SECTIONS.items():
    out.append(f"| {name} | " + " | ".join(str(count(o, g)) for g in ORDER) + " |")
out += [
    "", "## Comment l'ordre est fait", "",
    "1. D'abord ce qui touche le Goal, ensuite ce qui touche quelque chose de proche.",
    "2. Dans un groupe, par taille d'effet (et par euro) quand les unités sont les mêmes. Sinon, la preuve la plus solide et la plus française d'abord.",
    "3. Hors unités communes, **l'ordre est un jugement, pas une mesure** : deux rangs voisins peuvent être inversés.",
    "4. Un levier « inconnu » n'est pas un mauvais levier. Il n'a pas été évalué, ou aucune étude solide n'a été trouvée.",
    "5. Aucun levier n'est recommandé ici. Beaucoup ont un coût pour quelqu'un, et ce choix est politique.",
]
for o, (name, intro) in SECTIONS.items():
    out += ["", f"## {o}. {name}", "", intro]
    for g in ORDER[:4]:
        rs = [r for r in rows if r["objectif"] == o and r["groupe"] == g]
        if rs:
            out += ["", f"### {TITLES[g]}", "", "| Rang | Levier | Effet | Coût | Preuve | Réserve |", "|---|---|---|---|---|---|"]
            out += [f"| {r['rang']} | {r['levier']} | {r['effet']} | {r['cout']} | {r['preuve']} | {r['reserve'] or '—'} |" for r in rs]
    rs = [r for r in rows if r["objectif"] == o and r["groupe"] == "sans_effet"]
    if rs:
        out += ["", "### Testé : sans effet utile, contradictoire ou dans le mauvais sens", ""] + [f"- **{r['levier']}** : {r['effet'][0].lower() + r['effet'][1:]}." for r in rs]
    rs = [r for r in rows if r["objectif"] == o and r["groupe"] == "inconnu"]
    out += ["", "### Inconnu : aucune preuve utilisable trouvée", "", " ; ".join(r["levier"] for r in rs) + "."]
out += ["", "## Sources", "", "Chaque ligne renvoie à ses études par le champ `entrees` de `data/classement.jsonl` (identifiants de `data/leviers.jsonl`, avec les liens). Coût « non trouvé » : absent des sources lues, pas nul.", ""]
(HERE / "CLASSEMENT.md").write_text("\n".join(out), encoding="utf-8")
print("couverture complète ;", len(rows), "lignes ;", {o: [count(o, g) for g in ORDER] for o in SECTIONS})
