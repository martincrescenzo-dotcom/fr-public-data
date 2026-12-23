# fr-public-data: guide for agents

Votes of the French Parliament, built from the official open data of the
Assemblée nationale and the Sénat, as Parquet tables you can query with SQL.

## How to query

- **MCP:** the `parlement` server (DuckDB over the local Parquet files) runs your SQL.
  It returns at most 500 rows: aggregate in SQL, don't page.
- **Shell:** `duckdb -init out/load.sql`, or Python `duckdb.connect().execute(open('out/load.sql').read())`.
- **Everything else public in France:** the `datagouv` MCP server (data.gouv.fr: search
  datasets, read CSV rows). Use it for any subject these tables don't cover.

## Freshness: check before answering about recent votes

The data is a snapshot, refreshed only on demand (no scheduled job, by choice).
`out/manifest.json` gives the source files' Last-Modified dates. If the question concerns
votes after that date, rebuild first: `uv run build.py out` (about 20 s); the views read
the new files at the next query. Cite the source and its date in answers (Licence Ouverte
requires it).

Start with the two views; drop to the tables only when you need a column they lack.

| View | One row per |
|---|---|
| `an_votes_detail` | deputy × vote: date, title, result, name, group at the time, position |
| `senat_votes_detail` | senator × vote: date, title, name, group at the time, position |

## Tables

**Assemblée nationale** (16th legislature from July 2022, 17th from July 2024)

| Table | Content | Key |
|---|---|---|
| `an_scrutins` | every public vote: date, title, type, result, official totals, url | `scrutin_id` |
| `an_votes` | each deputy's position on each vote, with their group at the time | `scrutin_id`, `acteur_id` |
| `an_mises_au_point` | deputies who said afterwards they meant to vote otherwise | `scrutin_id`, `acteur_id` |
| `an_acteurs` | every deputy since 2002 (12th legislature), plus ministers and others the AN records: name, birth date, profession | `acteur_id` (PA…) |
| `an_mandats` | all their mandates: seat, groups, committees, with dates | `mandat_id`, `organe_id` |
| `an_organes` | groups, committees, constituencies: name, short name, dates | `organe_id` (PO…) |

**Sénat** (all public votes since October 2006)

| Table | Content | Key |
|---|---|---|
| `senat_scrutins` | every public vote: date, title, totals, url | `scrutin_id` = `session-numero` |
| `senat_votes` | each senator's position on each vote | `scrutin_id`, `senateur_id` |
| `senat_senateurs` | every senator in the Sénat's records, back to the 19th century (current group only): name, birth, profession | `senateur_id` (matricule) |
| `senat_groupes` | group membership history with dates | `senateur_id` |

Positions: `pour`, `contre`, `abstention`, `non_votant` (+ `non_votant_volontaire` at the AN).

## Traps: read before drawing conclusions

1. **Absent deputies are not in `an_votes`.** Only those who voted or were recorded as
   non-voting appear. Attendance or participation = votes cast ÷ votes held during the
   deputy's mandate (`an_mandats`, `type_organe = 'ASSEMBLEE'`), never a count of rows.
2. **Sénat votes are mostly cast by the group.** In an ordinary public vote one member
   casts the ballots of the whole group; a senator departs from the group's position only by
   asking. Senate "loyalty" or "rebellion" scores therefore measure group discipline by
   construction. Deputies vote in person, so the same measure means something at the AN.
3. **Motions de censure (`type_code = 'MOC'`) record only the `pour` votes.** Don't read the
   absence of a deputy as a vote against the government.
4. **`cause` explains structural non-votes at the AN:** `PAN` president of the Assemblée,
   `PSE` chairing the sitting, `MG` member of the government. Exclude these when measuring
   individual behaviour.
5. **Mises au point do not change the official result.** They record what a deputy says they
   meant to vote. Report both if they matter.
6. **Sénat group codes are legacy:** use the group name (`senat_groupes.groupe`); the code
   `UMP` means Les Républicains, `LREM` means RDPI, `CRC` means CRCE-K.
7. **`senat_senateurs.groupe_actuel` is today's group.** For the group at the time of a
   vote use `senat_votes_detail` (or join `senat_groupes` on dates).
8. **No common ID across chambers.** A deputy who became senator has a `PA…` id and a
   matricule; link on name + birth date.
9. **Known gaps in the sources, kept as published:**
   - `groupe_id = 'PO0'` (1,916 AN votes, Dec 2024–Apr 2026): no group given by the AN.
   - The 2024 Congrès vote (`VTCGR5L16V1`) has totals but no individual votes.
   - 29 Sénat votes (10,080 senator votes) have no row in `senat_scrutins`; they are in
     `senat_votes` but not in `senat_votes_detail`.
   - Individual votes differ from the official totals on 2 AN and 9 Sénat votes. For
     results, use the totals in `*_scrutins`; for behaviour, the individual rows.

## Example

```sql
-- How each group voted on the last 5 AN votes (group by numero: titles repeat)
SELECT date, numero, left(titre, 80) AS titre, groupe, position, count(*) AS n
FROM an_votes_detail
WHERE scrutin_id IN (SELECT scrutin_id FROM an_scrutins ORDER BY date DESC, numero DESC LIMIT 5)
GROUP BY ALL ORDER BY date DESC, numero DESC, groupe, n DESC;
```

## Research on levers for national objectives

`research/` holds desk research on what moves five French objectives (healthy life
expectancy, poverty, purchasing power, green space proximity, fulfilment at work):
reports, their notes, and `sources.jsonl` (every citation with its reading status and
evidence level). Start with `research/GOALS.md`, then `research/CLASSEMENT.md` (levers ranked),
`research/OGSM.md` (one OGSM per objective; Strategies are the best-proven levers) and
`research/README.md`; respect its reading-status rules.

## Other official sources (not loaded here)

- HATVP (hatvp.fr/open-data): declarations of interests of MPs, register of lobbyists.
- Older AN votes (14th, 15th legislatures): data.assemblee-nationale.fr archives, other format.
- Amendments: AN `Amendements` files; Sénat `Ameli` database (data.senat.fr).
- Elections, budget, companies, laws: search with the `datagouv` server.

## Maintaining this repo

`build.py` is the whole pipeline (stdlib + pyarrow): it downloads the official files,
writes the tables to `out/`, then `out/manifest.json` and `out/load.sql` (`views.sql` with
the absolute path of `out/`). A table with 0 rows stops the build. `out/` is not in git.
