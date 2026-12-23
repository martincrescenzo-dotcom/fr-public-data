"""Cibles « top 5 % des pays » pour santé, niveau de vie, espaces publics et bonheur.
Lancer : uv run --with openpyxl python research/top5_autres_objectifs.py (environ 1 min)."""
import io, json, statistics, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor

import openpyxl


def get(url):
    return urllib.request.urlopen(url, timeout=180).read()


def show(name, rows):
    """rows : (valeur, pays), plus haut = mieux ; top 5 % = nombre de pays arrondi au plus proche."""
    rows, k = sorted(rows, reverse=True), round(len(rows) * 0.05)
    fr = next((i, v) for i, (v, c) in enumerate(rows, 1) if c in ("France", "FRA"))
    return f"{name}: {len(rows)} pays, top {k}, cible >= {rows[k-1][0]:.2f} ({rows[k-1][1]}), France {fr[1]:.2f} (rang {fr[0]})"


def sante():
    d = json.loads(get("https://ghoapi.azureedge.net/api/WHOSIS_000002?$filter=SpatialDimType%20eq%20%27COUNTRY%27"))["value"]
    d = [r for r in d if r["Dim1"] == "SEX_BTSX"]
    y = max(r["TimeDim"] for r in d)
    f = next(r for r in d if r["TimeDim"] == y and r["SpatialDim"] == "FRA")
    h = {r["TimeDim"]: round(r["NumericValue"], 1) for r in d if r["SpatialDim"] == "FRA"}
    return show(f"Santé, OMS {y}", [(r["NumericValue"], r["SpatialDim"]) for r in d if r["TimeDim"] == y]) + \
        f"\n   incertitude France {f.get('Low')}-{f.get('High')} ; série {h}"


def niveau_de_vie():
    last = {}
    for r in json.loads(get("https://api.worldbank.org/pip/v1/pip?format=json&fill_gaps=false&country=all&year=all&povline=8.3")):
        if r["reporting_level"] != "national" or r["reporting_year"] < 2018:
            continue
        key = lambda x: (x["reporting_year"], x["welfare_type"] == "income")
        if r["country_code"] not in last or key(r) > key(last[r["country_code"]]):
            last[r["country_code"]] = r
    return show("Niveau de vie médian, $ PPA/jour", [(r["median"], r["country_name"]) for r in last.values()])


def espaces():
    d = json.loads(get("https://unstats.un.org/sdgapi/v1/sdg/Series/Data?seriesCode=EN_ACS_URB_OPENSP&pageSize=12000"))["data"]
    c = {}
    for r in d:
        if r["dimensions"].get("Cities", "NOCITI") != "NOCITI":
            c.setdefault(r["geoAreaName"], []).append(float(r["value"]))
    return show("Accès à un espace public ouvert, % (médiane des villes, pays à 5 villes ou plus)",
                [(statistics.median(v), k) for k, v in c.items() if len(v) >= 5])


def bonheur():
    ws = openpyxl.load_workbook(io.BytesIO(subprocess.check_output(["curl", "-sfL", "https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx"])), read_only=True).active
    rows = [r[:4] for r in ws.iter_rows(min_row=2, values_only=True) if r[0] and r[3]]
    y = max(r[0] for r in rows)
    s = {}
    for r in rows:
        s.setdefault(r[2], {})[int(r[0])] = r[3]
    up = sorted(((v[int(y)] - v[int(y) - 10], k, v[int(y) - 10]) for k, v in s.items() if int(y) in v and int(y) - 10 in v), reverse=True)
    rich = [x for x in up if x[2] >= 6.3]
    return show(f"Évaluation de sa vie, 0 à 10, {int(y)}", [(r[3], r[2]) for r in rows if r[0] == y]) + \
        f"\n   plus fortes hausses en 10 ans, départ >= 6,3 : {[(round(a, 2), b, round(c, 2)) for a, b, c in rich[:4]]} sur {len(rich)}"


with ThreadPoolExecutor(4) as ex:
    for f in [ex.submit(x) for x in (sante, niveau_de_vie, espaces, bonheur)]:
        print(f.result())
