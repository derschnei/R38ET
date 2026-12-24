# Concept — The Mechanism of R38ET

*A framework of principles, not a blueprint*

This page gives the overview: what the framework is built on, how it is organised and which mechanisms it adds. Terms are defined in [GLOSSARY](GLOSSARY.md); the mechanisms are described in detail in [MECHANISMS](MECHANISMS.md); the technologies it builds on are covered in [INTEGRATIONS](INTEGRATIONS.md).

## Theoretical Foundations

- **What do we want?** → **Safe and Just Space** — Doughnut Economics: social foundation inside ecological ceiling.
- **How can we organize?** → **R38ET mesh** — Ostrom's 8 principles: nested enterprises as the ladder.
- **Why do we want it?** → **Kelsen: law derived from law** — *lex superior* and the fundamental right at L8.

The sources and limits of these principles are examined in [PHILOSOPHY](PHILOSOPHY.md).

## Existing Technologies

R38ET does not invent a new transport, ledger or legal language. It builds on three existing technologies and adds only what they do not supply on their own:

- **Reticulum and LXMF** — a cryptography-based mesh stack that runs over any medium, with store-and-forward messages addressed to destination hashes rather than servers.
- **Git as the DAG ledger** — a content-addressed commit graph whose signed records carry author, parent and timestamp, making any rewrite detectable. R38ET stores `/norms` and `/wot` as signed Git DAGs, synced via `rngit`.
- **Catala** — a legal DSL that transliterates statutory prose into executable form so text and formal reading stay in one artifact. R38ET uses `catala check` to make scope conflicts visible before a norm enters the library, never to let the tool decide.

What each technology contributes, and where R38ET adds to it, is described in [INTEGRATIONS](INTEGRATIONS.md).

## The Architecture

### Nested Enterprises

| Scale | Legislative Board | Executive Committee | Norm Hierarchy | Judicial Instance |
| :---: | :--- | :--- | :--- | :--- |
| 8 | Global Assembly | Planetary Committee | Basic Human Rights — thinnest norm | Constitutional Court |
| 7 | Continental Council | Peace / Continental Coordination | Continental Accords | Court of Appeal |
| 6 | Federal Parliament | Justice & Social Equity | Federal Law | Administrative Court |
| 5 | State Senate | Transportation & Networks | State Acts | Criminal / Civil Court |
| 4 | Regional Congress | Production & Infrastructure | Regional Statutes | Administrative Tribunal |
| 3 | City Council | Housing, Health, Education Services | City Codes | Lay Assessor Court |
| 2 | District Bureau | Resource Distribution Workgroups | District Directives | Neighbourhood Council |
| 1 | Neighborhood Board | Political Voice | Local Agreements — densest norm | Dialogue, no procedure |
| 0 | Human | — | — | — |

L8 carries the thinnest, most binding norm — basic human rights — and L1 the densest, most local one — local agreements. Higher levels decide fewer things: the global assembly decides whether education is an inalienable right, while the neighbourhood decides whether a school is built.

### Address space

Councils and committees together must fit into an address space. Today that is 29 bits for councils and committees, against 33 bits for humanity — about 8.59 billion people. These are parameters, not constants. A generation with a different population writes different numbers; the relationship between them does not change. With 8 levels, plena of 16 people and a branching factor of 16, the address space closes at a single council at the top. The eight is derived, not decreed.

Each board receives one ledger address and, at levels 1–6, one rounded map tile; each living human holds one biocapacity tile and belongs to one board. Tiles are containers: any number of boards may share one, and a tile at neighbourhood level is deliberately coarse — findable, not traceable. The exact definitions of the addresses and tiles, and their legal values, are in the [GLOSSARY](GLOSSARY.md#spatial-tiles-and-addresses).

### Mesh mechanisms

The mesh layer adds three mechanisms that the existing technologies do not supply on their own. Each has its own entry in [GLOSSARY](GLOSSARY.md) and its full description — flow, rules and code references — in [MECHANISMS](MECHANISMS.md):

- **SAS commit-reveal handshake (face-to-face)** — binds proof of physical presence to a commitment opened only later, without exposing identity before use. It operates at two points: admitting changes to the Web of Trust and ratifying council decisions.
- **Web of Trust (WoT)** — builds on the handshake to enforce one person, one voice and to make the delegation chain verifiable end to end, from L8 back to the persons who mandated each delegate.
- **Norm Ledger and NormLinter** — norms are amended as signed commits in the `/norms` Git DAG and checked with `catala check` before merge. The planned NormLinter checks deontological logic, fails closed and flags violations, but never decides; an override by a council is recorded with the flag still attached.

The data carried by the ledgers is specified in [`schemas/r38et.schema.json`](../schemas/r38et.schema.json) and [`schemas/governance.json`](../schemas/governance.json); every field is listed in the [GLOSSARY](GLOSSARY.md#data-model-fields).
