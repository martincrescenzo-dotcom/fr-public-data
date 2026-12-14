# fr-public-data

Every public vote of the French Parliament, with how each deputy and senator voted, as
Parquet tables rebuilt daily from official open data. Built to be queried by AI agents
(MCP) and by anyone with DuckDB.

- Assemblée nationale: 16th and 17th legislatures (2022 onwards), about 14,500 votes and
  2.1 million individual votes, plus every deputy since 2002.
- Sénat: all public votes since 2006, about 5,000 votes and 1.7 million individual votes.

Download: the [`data` release](../../releases/tag/data). Table guide and pitfalls:
[AGENTS.md](AGENTS.md).

```sql
-- duckdb -init views.sql
SELECT groupe, position, count(*) FROM an_votes_detail
WHERE date >= DATE '2026-01-01' GROUP BY ALL ORDER BY 1, 3 DESC;
```

**Use with Claude Code or any MCP client:** clone the repo and open it; `.mcp.json`
declares a DuckDB server preloaded with the tables, and the data.gouv.fr server. Needs
[uv](https://docs.astral.sh/uv/).

## Sources and licence

Data: © Assemblée nationale (data.assemblee-nationale.fr) and Sénat (data.senat.fr), under
the Licence Ouverte / Open Licence. Reformatted only; nothing is corrected or removed.
Each source's last update date is in `manifest.json`. Code: MIT.
