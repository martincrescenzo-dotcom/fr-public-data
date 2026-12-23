"""Recalcule les cibles mondiales de pauvreté (Banque mondiale, PIP). python3 top5_monde.py (1 à 3 min)."""
import json, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.worldbank.org/pip/v1/pip?format=json&fill_gaps=false"


def pip(**k):
    url = API + "".join(f"&{a}={b}" for a, b in k.items())
    return json.load(urllib.request.urlopen(url, timeout=300))


latest = {}  # dernière enquête nationale depuis 2018, revenu préféré à consommation
for r in pip(country="all", year="all", povline=8.3):
    if r["reporting_year"] < 2018 or not (r["reporting_level"] == "national" or r["country_code"] in ("ARG", "SUR")):
        continue
    key = lambda x: (x["reporting_year"], x["welfare_type"] == "income")
    if r["country_code"] not in latest or key(r) > key(latest[r["country_code"]]):
        latest[r["country_code"]] = r


def share(r, line):
    x = pip(country=r["country_code"], year=r["reporting_year"], povline=round(line, 2),
            welfare_type=r["welfare_type"], reporting_level=r["reporting_level"])
    return round(x[0]["headcount"] * 100, 1), r["country_name"], r["reporting_year"]


def show(name, rows):
    rows, k = sorted(rows), round(len(rows) * 0.05)
    fr = next((i, x) for i, x in enumerate(rows, 1) if x[1] == "France")
    print(f"{name}: {len(rows)} pays, top 5 % = {k} pays, cible <= {rows[k-1][0]} % ({rows[k-1][1]}), France {fr[1][0]} % (rang {fr[0]})")


line = 0.6 * latest["FRA"]["median"]
allc = list(latest.values())
income = [r for r in allc if r["welfare_type"] == "income"]
with ThreadPoolExecutor(4) as ex:
    show(f"Seuil fixe {line:.2f} $ PPA/jour", list(ex.map(lambda r: share(r, line), allc)))
    show("Seuil relatif 60 %, enquetes de revenu", list(ex.map(lambda r: share(r, 0.6 * r["median"]), income)))
