# /// script
# requires-python = ">=3.11"
# dependencies = ["pyarrow>=17"]
# ///
"""Build Parquet tables of French parliamentary votes from official open data.

Sources (all Licence Ouverte / Etalab):
  Assemblée nationale  https://data.assemblee-nationale.fr  (votes, deputies, organs)
  Sénat                https://data.senat.fr                (Dosleg votes, senators)

Usage: uv run build.py [out_dir]   (default: out/)
"""

import csv
import io
import json
import sys
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "out")
AN = "https://data.assemblee-nationale.fr/static/openData/repository"
AN_LEGISLATURES = [16, 17]
AN_AMO = f"{AN}/17/amo/tous_acteurs_mandats_organes_xi_legislature/AMO30_tous_acteurs_tous_mandats_tous_organes_historique.json.zip"
SENAT_DOSLEG = "https://data.senat.fr/data/dosleg/dosleg.zip"
SENAT_SENATEURS = "https://data.senat.fr/data/senateurs/ODSEN_GENERAL.csv"
SENAT_GROUPES = "https://data.senat.fr/data/senateurs/ODSEN_HISTOGROUPES.csv"

manifest = {"tables": {}, "sources": {}}  # no build time: the file changes only when the data does


def get(url: str) -> tuple[bytes, str]:
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "fr-public-data-build"})
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read(), r.headers.get("Last-Modified")
        except Exception as e:  # network hiccups on government servers are common
            if attempt == 3:
                raise
            print(f"retry {url}: {e}", file=sys.stderr)
            time.sleep(10 * (attempt + 1))


def fetch(url: str, tries: int = 1) -> bytes:
    """tries > 1: the Assemblée's cache sometimes serves the previous day's file; keep the newest."""
    best = None
    for _ in range(tries):
        data, modified = get(url)
        stamp = parsedate_to_datetime(modified) if modified else datetime.min.replace(tzinfo=timezone.utc)
        if best is None or stamp > best[0]:
            best = (stamp, data, modified)
    manifest["sources"][url] = best[2]
    return best[1]


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def text(x):
    """AN JSON encodes XML nil as {"@xsi:nil": "true"}; treat it as None."""
    return None if isinstance(x, dict) or x in ("", None) else x


def write(name: str, rows: list[dict], schema: pa.Schema):
    OUT.mkdir(parents=True, exist_ok=True)
    if not rows:  # a source changed format or served an empty file: fail, keep yesterday's release
        sys.exit(f"{name}: 0 rows, aborting")
    table = pa.Table.from_pylist(rows, schema=schema)
    pq.write_table(table, OUT / f"{name}.parquet", compression="zstd")
    manifest["tables"][name] = table.num_rows
    print(f"{name}: {table.num_rows:,} rows")


S, I, D, B = pa.string(), pa.int32(), pa.date32(), pa.bool_()


def d(s):
    return datetime.strptime(s[:10], "%Y-%m-%d").date() if s else None


# --- Assemblée nationale: votes -------------------------------------------------
POSITIONS = {"pours": "pour", "contres": "contre", "abstentions": "abstention",
             "nonVotants": "non_votant", "nonVotantsVolontaires": "non_votant_volontaire"}
an_scrutins, an_votes, an_corrections = [], [], []
for leg in AN_LEGISLATURES:
    z = zipfile.ZipFile(io.BytesIO(fetch(f"{AN}/{leg}/loi/scrutins/Scrutins.json.zip", tries=3)))
    for n in z.namelist():
        if not n.endswith(".json"):
            continue
        s = json.loads(z.read(n))["scrutin"]
        dec = s["syntheseVote"]["decompte"]
        uid = s["uid"]
        an_scrutins.append({
            "scrutin_id": uid, "legislature": int(s["legislature"]), "numero": int(s["numero"]),
            "date": d(s["dateScrutin"]), "type_code": s["typeVote"]["codeTypeVote"],
            "type": s["typeVote"]["libelleTypeVote"], "titre": text(s.get("titre")),
            "sort": s["sort"]["code"], "demandeur": text((s.get("demandeur") or {}).get("texte")),
            "votants": int(s["syntheseVote"]["nombreVotants"]),
            "exprimes": int(s["syntheseVote"]["suffragesExprimes"]),
            "pour": int(dec["pour"]), "contre": int(dec["contre"]),
            "abstentions": int(dec["abstentions"]), "non_votants": int(dec["nonVotants"]),
            "url": f"https://www.assemblee-nationale.fr/dyn/{leg}/scrutins/{s['numero']}",
        })
        for g in as_list(s["ventilationVotes"]["organe"]["groupes"]["groupe"]):
            for key, pos in POSITIONS.items():
                bloc = (g["vote"].get("decompteNominatif") or {}).get(key)
                for v in as_list((bloc or {}).get("votant")):
                    an_votes.append({
                        "scrutin_id": uid, "acteur_id": v["acteurRef"], "mandat_id": v["mandatRef"],
                        "groupe_id": g["organeRef"], "position": pos,
                        "par_delegation": v.get("parDelegation") == "true",
                        "cause": v.get("causePositionVote"),
                    })
        for key, pos in POSITIONS.items():
            for bloc in as_list((s.get("miseAuPoint") or {}).get(key)):
                for v in as_list((bloc or {}).get("votant")):
                    an_corrections.append({"scrutin_id": uid, "acteur_id": v["acteurRef"], "position_voulue": pos})

write("an_scrutins", an_scrutins, pa.schema([
    ("scrutin_id", S), ("legislature", I), ("numero", I), ("date", D), ("type_code", S), ("type", S),
    ("titre", S), ("sort", S), ("demandeur", S), ("votants", I), ("exprimes", I), ("pour", I),
    ("contre", I), ("abstentions", I), ("non_votants", I), ("url", S)]))
write("an_votes", an_votes, pa.schema([
    ("scrutin_id", S), ("acteur_id", S), ("mandat_id", S), ("groupe_id", S), ("position", S),
    ("par_delegation", B), ("cause", S)]))
write("an_mises_au_point", an_corrections, pa.schema([
    ("scrutin_id", S), ("acteur_id", S), ("position_voulue", S)]))
del an_votes

# --- Assemblée nationale: people, mandates, organs ------------------------------
z = zipfile.ZipFile(io.BytesIO(fetch(AN_AMO, tries=3)))
acteurs, mandats, organes = [], [], []
for n in z.namelist():
    if "/acteur/" in n:
        a = json.loads(z.read(n))["acteur"]
        ec = a["etatCivil"]
        prof = a.get("profession") or {}
        acteurs.append({
            "acteur_id": a["uid"]["#text"] if isinstance(a["uid"], dict) else a["uid"],
            "civilite": ec["ident"]["civ"], "prenom": ec["ident"]["prenom"], "nom": ec["ident"]["nom"],
            "date_naissance": d(text(ec["infoNaissance"].get("dateNais"))),
            "date_deces": d(text(ec.get("dateDeces"))),
            "profession": text(prof.get("libelleCourant")),
        })
        for m in as_list(a["mandats"]["mandat"]):
            lieu = (m.get("election") or {}).get("lieu") or {}
            mandats.append({
                "mandat_id": m["uid"], "acteur_id": acteurs[-1]["acteur_id"],
                "type_organe": m.get("typeOrgane"), "organe_id": as_list(m["organes"]["organeRef"])[0],
                "legislature": int(m["legislature"]) if text(m.get("legislature")) else None,
                "date_debut": d(text(m.get("dateDebut"))), "date_fin": d(text(m.get("dateFin"))),
                "qualite": text((m.get("infosQualite") or {}).get("codeQualite")),
                "departement": text(lieu.get("departement")), "circonscription": text(lieu.get("numCirco")),
            })
    elif "/organe/" in n:
        o = json.loads(z.read(n))["organe"]
        vie = o.get("viMoDe") or {}
        organes.append({
            "organe_id": o["uid"], "type": o.get("codeType"), "libelle": text(o.get("libelle")),
            "abrege": text(o.get("libelleAbrev")) or text(o.get("libelleAbrege")),
            "legislature": int(o["legislature"]) if text(o.get("legislature")) else None,
            "date_debut": d(text(vie.get("dateDebut"))), "date_fin": d(text(vie.get("dateFin"))),
        })
write("an_acteurs", acteurs, pa.schema([
    ("acteur_id", S), ("civilite", S), ("prenom", S), ("nom", S), ("date_naissance", D),
    ("date_deces", D), ("profession", S)]))
write("an_mandats", mandats, pa.schema([
    ("mandat_id", S), ("acteur_id", S), ("type_organe", S), ("organe_id", S), ("legislature", I),
    ("date_debut", D), ("date_fin", D), ("qualite", S), ("departement", S), ("circonscription", S)]))
write("an_organes", organes, pa.schema([
    ("organe_id", S), ("type", S), ("libelle", S), ("abrege", S), ("legislature", I),
    ("date_debut", D), ("date_fin", D)]))


# --- Sénat: votes from the Dosleg PostgreSQL dump -------------------------------
def copy_blocks(sql: str, tables: set[str]) -> dict[str, list[list]]:
    """Parse the tab-separated COPY ... FROM stdin blocks of a pg_dump."""
    out, cur, cols = {}, None, None
    for line in sql.splitlines():
        if cur:
            if line == "\\.":
                cur = None
                continue
            out[cur].append(dict(zip(cols, (None if f == "\\N" else f for f in line.split("\t")))))
        elif line.startswith("COPY "):
            name = line.split()[1]
            if name in tables:
                cur = name
                cols = [c.strip() for c in line[line.index("(") + 1:line.index(")")].split(",")]
                out[cur] = []
    return out


z = zipfile.ZipFile(io.BytesIO(fetch(SENAT_DOSLEG)))
dump = z.read(z.namelist()[0]).decode("utf-8")
t = copy_blocks(dump, {"scr", "votsen", "posvot", "stavot"})
del dump
posvot = {r["posvotcod"]: r["posvotlib"].replace("-", "_") for r in t["posvot"]}
stavot = {r["stavotidt"]: r["stavotlib"] for r in t["stavot"]}


def i(x):
    return int(x) if x is not None else None


write("senat_scrutins", [{
    "scrutin_id": f"{r['sesann']}-{r['scrnum']}", "session": int(r["sesann"]), "numero": int(r["scrnum"]),
    "date": d(r["scrdateff"] or r["scrdat"]), "intitule": r["scrint"],
    "votants": i(r["scrvot"]), "exprimes": i(r["scrsuf"]), "pour": i(r["scrpou"]), "contre": i(r["scrcon"]),
    "majorite": i(r["scrmaj"]),
    "url": f"https://www.senat.fr/scrutin-public/{r['sesann']}/scr{r['sesann']}-{r['scrnum']}.html",
} for r in t["scr"]], pa.schema([
    ("scrutin_id", S), ("session", I), ("numero", I), ("date", D), ("intitule", S), ("votants", I),
    ("exprimes", I), ("pour", I), ("contre", I), ("majorite", I), ("url", S)]))
write("senat_votes", [{
    "scrutin_id": f"{r['sesann']}-{r['scrnum']}", "senateur_id": r["senmat"].strip(),
    "position": posvot.get(r["posvotcod"]), "statut": None if r["stavotidt"] == "0" else stavot.get(r["stavotidt"]),
    "delegant_id": r["senmatdel"].strip() if r["senmatdel"] else None,
} for r in t["votsen"]], pa.schema([
    ("scrutin_id", S), ("senateur_id", S), ("position", S), ("statut", S), ("delegant_id", S)]))
del t


# --- Sénat: senators and group history ------------------------------------------
def odsen(url):
    lines = fetch(url).decode("latin-1").splitlines()
    return list(csv.DictReader(l for l in lines if not l.startswith("%")))


write("senat_senateurs", [{
    "senateur_id": r["Matricule"], "civilite": r["Qualité"], "nom": r["Nom usuel"], "prenom": r["Prénom usuel"],
    "etat": r["État"], "date_naissance": d(r["Date naissance"]), "date_deces": d(r["Date de décès"]),
    "groupe_actuel": r["Groupe politique"] or None, "circonscription": r["Circonscription"] or None,
    "categorie_professionnelle": r["Catégorie professionnelle"] or None,
    "profession": r["Description de la profession"] or None,
} for r in odsen(SENAT_SENATEURS)], pa.schema([
    ("senateur_id", S), ("civilite", S), ("nom", S), ("prenom", S), ("etat", S), ("date_naissance", D),
    ("date_deces", D), ("groupe_actuel", S), ("circonscription", S), ("categorie_professionnelle", S),
    ("profession", S)]))
write("senat_groupes", [{
    "senateur_id": r["Matricule"], "groupe_code": r["Code du groupe politique"],
    "groupe": r["Nom court du groupe politique"], "fonction": r["Nom court fonction"] or None,
    "date_debut": d(r["Date de début d'appartenance"]), "date_fin": d(r["Date de fin d'appartenance"]),
} for r in odsen(SENAT_GROUPES)], pa.schema([
    ("senateur_id", S), ("groupe_code", S), ("groupe", S), ("fonction", S), ("date_debut", D), ("date_fin", D)]))

(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
views = (Path(__file__).parent / "views.sql").read_text()
(OUT / "load.sql").write_text(views.replace("SET VARIABLE base = 'out/';", f"SET VARIABLE base = '{OUT.resolve()}/';"))
print("done")
