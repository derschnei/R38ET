# Concept — The Mechanism of R38ET

## The Architecture

### Address space

Councils and committees together must fit into an address space. Today that is 29 bits for councils and committees, against 33 bits for humanity — about 8.59 billion people. These are parameters, not constants. A generation with a different population writes different numbers; the relationship between them does not change. With 8 levels, plena of 16 people and a branching factor of 16, the address space closes at a single council at the top. The eight is derived, not decreed.

Each board receives one ledger address and, at levels 1–6, one rounded map tile; each living user holds one biocapacity tile and belongs to one board. Tiles are containers: any number of boards may share one, and a tile at neighbourhood level is deliberately coarse — findable, not traceable. The exact definitions of the addresses and tiles, and their legal values, are in the [GLOSSARY](GLOSSARY.md#spatial-tiles-and-addresses).

### Mesh mechanisms

The mesh layer adds three mechanisms that the existing technologies do not supply on their own. Each has its own entry in [GLOSSARY](GLOSSARY.md) and its full description — flow, rules and code references — in [MECHANISMS](MECHANISMS.md):

- **SAS commit-reveal handshake (face-to-face)** — binds proof of physical presence to a commitment opened only later, without exposing identity before use. It operates at two points: admitting changes to the Web of Trust and ratifying council decisions.
- **Web of Trust (WoT)** — builds on the handshake to enforce one person, one voice and to make the delegation chain verifiable end to end, from L8 back to the persons who mandated each delegate.
- **Distributed Ledger (`/wot`, `/norms`) and NormLinter** — the Web of Trust decides what gets added to the signed Git ledgers, synced via `rngit`; norms are amended as commits in `/norms` and checked with `catala check` before merge. The planned NormLinter checks deontological logic, fails closed and flags violations, but never decides; an override by a council is recorded with the flag still attached.

The data carried by the ledgers is specified in [`schemas/r38et.schema.json`](../schemas/r38et.schema.json); every type and field is listed in the [GLOSSARY](GLOSSARY.md#data-model).
