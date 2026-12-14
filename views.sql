-- Loads the latest release into an in-memory DuckDB (about 10 MB, a few seconds).
-- Used by the MCP server (.mcp.json) and by: duckdb -init views.sql
-- Local build instead: replace the base URL with 'out/'.
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://github.com/OWNER/fr-public-data/releases/download/data/';

CREATE TABLE an_scrutins       AS FROM read_parquet(getvariable('base') || 'an_scrutins.parquet');
CREATE TABLE an_votes          AS FROM read_parquet(getvariable('base') || 'an_votes.parquet');
CREATE TABLE an_mises_au_point AS FROM read_parquet(getvariable('base') || 'an_mises_au_point.parquet');
CREATE TABLE an_acteurs        AS FROM read_parquet(getvariable('base') || 'an_acteurs.parquet');
CREATE TABLE an_mandats        AS FROM read_parquet(getvariable('base') || 'an_mandats.parquet');
CREATE TABLE an_organes        AS FROM read_parquet(getvariable('base') || 'an_organes.parquet');
CREATE TABLE senat_scrutins    AS FROM read_parquet(getvariable('base') || 'senat_scrutins.parquet');
CREATE TABLE senat_votes       AS FROM read_parquet(getvariable('base') || 'senat_votes.parquet');
CREATE TABLE senat_senateurs   AS FROM read_parquet(getvariable('base') || 'senat_senateurs.parquet');
CREATE TABLE senat_groupes     AS FROM read_parquet(getvariable('base') || 'senat_groupes.parquet');

-- One row per deputy per vote, with names, group at the time of the vote and the vote's subject.
CREATE VIEW an_votes_detail AS
SELECT s.date, s.legislature, s.numero, s.titre, s.sort, s.type_code,
       a.prenom, a.nom, o.abrege AS groupe, v.position, v.par_delegation, v.cause,
       v.scrutin_id, v.acteur_id, v.groupe_id, s.url
FROM an_votes v
JOIN an_scrutins s USING (scrutin_id)
JOIN an_acteurs a USING (acteur_id)
LEFT JOIN an_organes o ON o.organe_id = v.groupe_id;

-- One row per senator per vote, with the group the senator belonged to on the day of the vote.
-- Group names, not codes: the Sénat keeps legacy codes (UMP = Les Républicains, LREM = RDPI, CRC = CRCE-K).
-- senat_groupes has one row per function held, so memberships overlap: keep one per vote.
CREATE VIEW senat_votes_detail AS
SELECT s.date, s.session, s.numero, s.intitule,
       n.prenom, n.nom, g.groupe, v.position, v.statut, v.delegant_id,
       v.scrutin_id, v.senateur_id, s.url
FROM senat_votes v
JOIN senat_scrutins s USING (scrutin_id)
JOIN senat_senateurs n USING (senateur_id)
LEFT JOIN senat_groupes g ON g.senateur_id = v.senateur_id
     AND s.date >= coalesce(g.date_debut, DATE '1900-01-01')
     AND s.date <= coalesce(g.date_fin, DATE '2999-12-31')
QUALIFY row_number() OVER (PARTITION BY v.scrutin_id, v.senateur_id
                           ORDER BY g.groupe_code = 'AUCUN', g.date_debut DESC NULLS LAST) = 1;
