# Research: levers for five French national objectives

Desk research (December 2026) on what moves five objectives, stated by the author in
French and kept verbatim:

1. la progression de l'espérance de vie en bonne santé
2. la reduction du taux de la population en dessous du seuil de pauvreté
3. la progression du pouvoir d'achat local et en relativité internationale
4. la progression de la proximité des citoyens à des espaces verts
5. bonheurs des gents par la realisation personnelle / vocation (pas forcement manuelle)

Framework: OGSM (Objectives, Goals, Strategies, Measures), classic definition. Goals are
the observable results that show an objective advancing. Target values are the
level of the top 5% of countries, where a fair comparison exists (`GOALS.md`).
Study 2 adds two levels below each Goal: *moteurs* (intermediate outcomes, not
actionable, e.g. employment of 55–64-year-olds) and *leviers actionnables* (instruments a
public actor sets directly, e.g. the minimum legal retirement age), kept only with causal
evidence or listed apart as unproven. The chain is Objective, Goals, moteurs, Strategies,
Measures. Strategies are the best-proven levers, picked by a stated rule; the author keeps
the dates, the order between objectives and a veto.

## Start here (agents)

0. `GOALS.md`: one page, every Goal, its target or why it has none.
   Then `OGSM.md`: the five OGSMs. It holds the only ranking of drivers and Strategies.
   Then `CLASSEMENT.md`: every lever studied, grouped by what it does to the Goal; no ranking.
1. `data/goals.jsonl`, `data/moteurs.jsonl`, `data/strategies.jsonl` and `data/leviers.jsonl`: every level of the chain, structured.
2. `data/indicateurs.jsonl`: every indicator value used, with year, producer, source.
3. `03-pauvrete/report.md` for poverty: numbered Goals and the strictest sources. It
   supersedes studies 1 and 2 for objective 2.
   `02-leviers-causaux/report.md` for the other objectives; it supersedes study 1.
4. `flags.jsonl` before quoting anything: weak, borderline, corrected or conflicting sources.

## Layout

| Path | Content |
|---|---|
| `data/goals.jsonl` | One Goal per line: objective, direction, official indicator, producer, frequency, role (principal or guard-rail), limits |
| `data/leviers.jsonl` | One lever–study pair per line: moteur, instrument, actor, study, design, evidence level, effect, conditions, who disputes it, effects on other objectives, evaluation status, sources |
| `data/moteurs.jsonl` | Drivers: rank, definition, weight or link to the Goal, nature of that link, sources, and the reason when no Strategy pushes it |
| `data/strategies.jsonl` | Strategies: rank, drivers pushed, levers behind it, what is proven, strength, limit, who decides, measure and starting value |
| `data/indicateurs.jsonl` | Indicator values: objective, indicator, producer, area, population, value, unit, year, source, remark |
| `01-leviers-et-goals/` | Study 1: report, notes, verification logs |
| `02-leviers-causaux/` | Study 2: report, notes, verification logs |
| `GOALS.md` | All 19 Goals on one page; `top5_autres_objectifs.py` recomputes the non-poverty targets |
| `03-pauvrete/` | Poverty: Goals set at the top 5% of countries, feasibility, what is known of the levers; `top5_monde.py` recomputes the world targets |
| `04-sens-de-la-vie/` | Life meaning: proposed building blocks. An inference, labelled as such, not a finding |
| `OGSM.md`, `ogsm.py` | The five OGSMs; the script refuses to write the page if a level is empty, a driver has neither a Strategy nor an explained hole, or a Strategy lacks a source or a measure |
| `CLASSEMENT.md`, `classement.py` | All levers grouped by effect on the Goal; the script checks that every lever in `leviers.jsonl` is covered, then writes the page from `data/classement.jsonl` |
| `data/retraits.jsonl` | Sources withdrawn on 23 December 2026, with the reason |
| `*/verification/*.jsonl` | One line per source checked: URL, version actually read, publisher, blue chip or not, access, action (confirmed, corrected, replaced, deleted, restored) |
| `flags.jsonl` | Every source an agent should treat with care, with the reason |
| `flags_manual.jsonl` | The judgment calls behind part of `flags.jsonl` |
| `sources.jsonl` | Every citation in the notes and reports, one per line, with its context; `status` is `read`, `read_other_version` or `read_abstract_only` (inferred from the line: the verification logs are authoritative) |
| `sync.py` | Rebuilds this folder from the working copies |

## How the sources were checked

802 source checks were run in December 2026. **They were not all full reads:** 100 sources
could not be opened at first (their claims were re-sourced, deleted, or restored after a
later read), and many journal articles were read only as abstracts. Claims were confirmed, corrected to match the source, re-sourced to a
blue-chip source, or deleted. Sources blocked to automated readers were then read in an
ordinary browser where the site served them without any challenge; sites showing a
CAPTCHA or bot check were left unread and their claims deleted. No block was bypassed.

**Blue chip** = official statistics and public institutions (INSEE, DREES, DARES, Eurostat,
OECD, WHO, IMF, EU institutions, Cour des comptes, France Stratégie, CAE, parliaments…),
peer-reviewed journals, working-paper series of recognised research institutions (NBER,
IZA, CEPR, IPP, OFCE, CREST…), and established non-partisan research bodies. Not blue chip,
removed: press, blogs, lobbies and industry, advocacy groups and partisan think tanks,
unions, consultancies, student theses, unpublished preprints.

**Reading status** in the notes: `lu` = the passage was read in the cited document;
`lu (version …)` = read in another version of the same work (working paper, author copy,
abstract only, browser): check `flags.jsonl` before relying on the exact figure.

**Evidence level** (study 2): 1 meta-analysis or systematic review, 2 randomised trial,
3 quasi-experiment, 4 simulation or model, 5 observational association.

**Stricter rule since 23 December 2026, applied to all five objectives:** no study known
only second-hand, and no second-tier journal read only as an abstract. Abstracts from
first-tier journals stay, labelled (Bloom 2013, Crépon 2013, Baker 2008, Ettehad 2016,
Nickow 2024, Fan 2025), as do three full Cochrane abstracts (falls, back pain, colorectal
screening). A second pass the
same day read the originals of studies cited through another document; four findings were
corrected (see `flags.jsonl`). The critics named in `conteste_par` were not re-checked in
that pass: some are reported by another source. Working notes and study 1 are kept as history, marked
"archive": do not cite them.

## Flag types in flags.jsonl

| flag | meaning |
|---|---|
| `not_blue_chip_removed` | A non-blue-chip source was replaced or its claim deleted |
| `unreadable_claim_deleted` | A blue-chip source could not be read; its claim was deleted |
| `read_other_version` | Read in another version than the one first cited |
| `note_error_corrected` | The research note misstated the source; corrected |
| `restored_after_browser_read` | Deleted, then restored after reading it in a browser |
| `wrongly_withdrawn_restored` | Withdrawn by mistake, original then read, restored |
| `not_reviewed_again` | Known limit of the last review |
| `borderline_blue_chip`, `borderline_host` | Judgment call on the source or where it is hosted |
| `abstract_only`, `working_paper_only` | Full or published text not read |
| `source_internal_error` | The official source contradicts itself |
| `sources_disagree` | Two blue-chip sources give different values |
| `conflict_of_interest` | Authors linked to what they evaluate |

## Querying

```sh
jq -c 'select(.niveau_preuve != null and .niveau_preuve <= 2)' research/data/leviers.jsonl
jq -c 'select(.objectif == 2)' research/data/goals.jsonl
jq -r '.flag' research/flags.jsonl | sort | uniq -c
```

Third-party documents are cited by URL, not copied: most are under copyright.
