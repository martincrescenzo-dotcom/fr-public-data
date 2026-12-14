# fr-public-data

Every public vote of the French Parliament, with how each deputy and senator voted, as
Parquet tables built on demand from official open data. Built to be queried by AI agents
(MCP) and by anyone with DuckDB.

- Assemblée nationale: 16th and 17th legislatures (2022 onwards), about 14,500 votes and
  2.1 million individual votes, plus every deputy since 2002.
- Sénat: all public votes since 2006, about 5,000 votes and 1.7 million individual votes.

Build: `uv run build.py out` (about 20 s, needs [uv](https://docs.astral.sh/uv/)).
Table guide and pitfalls: [AGENTS.md](AGENTS.md).

```sql
-- duckdb -init out/load.sql
SELECT groupe, position, count(*) FROM an_votes_detail
WHERE date >= DATE '2026-01-01' GROUP BY ALL ORDER BY 1, 3 DESC;
```

**Use with Claude Code or any MCP client:** after a build, add a DuckDB MCP server:
`claude mcp add parlement -- uvx mcp-server-motherduck --db-path :memory: --read-write --init-sql "$PWD/out/load.sql"`

## Research

[`research/`](research/README.md): two desk-research reports on the levers that move five
French national objectives, with their notes and an index of every source cited.

## Sources and licence

Data: © Assemblée nationale (data.assemblee-nationale.fr) and Sénat (data.senat.fr), under
the Licence Ouverte / Open Licence. Reformatted only; nothing is corrected or removed.
Each source's last update date is in `manifest.json`. Code: MIT.
