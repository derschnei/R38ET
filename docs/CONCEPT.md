# Concept — The Mechanism of R38ET

*A framework of principles, not a blueprint*

## What this document is

PHILOSOPHY.md states why R38ET exists. MANIFESTO.md states it in public, briefly. This document sits between them: it describes the mechanism — the rules that make the framework act, and act identically, on every level.

R38ET is a framework whose rules and mechanics read and act the same on every level. That sameness is the whole design. A rule that holds in a neighbourhood plenum and a rule that holds in a world assembly are the same rule, applied to a different set of members.

For that reason the framework deliberately does not found itself on nations, continents, or fixed member counts. Those are descriptions of the world as it is today. A constitution that names today's states as its building blocks is wrong within decades — not because the states are bad, but because they are contingent. Borders move, unions form and dissolve, populations grow and shrink, and names change. A framework that treated any of this as structure would need to be rewritten by the very generation it is meant to serve, and every rewriting of a constitution reopens the questions the constitution was supposed to settle.

What is fixed are principles. What varies are the numbers a given generation writes into them: the size of a plenum, the width of an address space, the number of levels that follows from both. This document states the principles and, where a number is unavoidable, marks it as an example.

In this development phase, R38ET focuses strictly on the **architecture** — the structural mechanics of what happens when a council decides, delegates, or ratifies a norm. Concrete procedural rules (such as which voting or consensus procedure a council uses internally) are deliberately left out of scope so the community can develop them over time, drawing on Ostrom's principles and lived practice.

## Theoretical Foundations

The framework draws on three theoretical models that shape its governance structure without dictating its code:

**Doughnut Economics.** Kate Raworth's doughnut places a social foundation — the deprivation below which no one should fall — inside an ecological ceiling — the pressure above which the earth system is damaged. R38ET takes the double constraint: an order is judged both by what it fails to provide and by what it consumes to provide it, and neither measure may excuse the other. The planetary boundaries framework (Rockström et al., 2009; updated 2023) supplies the ceiling's quantitative source.

**Ostrom's design principles.** Elinor Ostrom's eight principles from *Governing the Commons* (1990) — clearly defined boundaries, congruence between rules and local conditions, participation of the affected in modifying rules, accountable monitoring, graduated sanctions, accessible conflict resolution, recognised right to organise, and nested enterprises — are the closest ancestor of the nine-level ladder (L0–L8). Nested enterprises is the structural forerunner of the cascade: the same problem, a local decision with consequences one level up, is solved by nesting rather than centralisation.

**Kelsen and the norm hierarchy.** Hans Kelsen's *Pure Theory of Law* (1934) describes a legal order as a hierarchy of norms, each deriving validity from a higher one. R38ET takes this as a formal method, not as a theory of who should rule. The hierarchy is the model for the norm ladder and the *lex specialis* mechanism, in which a more specific norm displaces a general one in its own domain.

## Existing Technologies

R38ET does not invent its software infrastructure from scratch. Each layer of `sp0t_node` rests on existing information technologies:

**Reticulum and LXMF.** Reticulum is a cryptography-based networking stack that runs over any medium able to carry packets — LoRa radio, packet radio, serial links, TCP — and assumes the medium is unreliable rather than treating that as an exception. LXMF is the message format layered on it: store-and-forward, addressed to destination hashes rather than to servers, so delivery does not require an operator who can be found and switched off. An assembly that requires a functioning state to deliberate cannot outlast one; Reticulum and LXMF are why the mesh does not.

**Catala.** Catala is a domain-specific language for transliterating legal texts into executable form, designed so that statutory prose and the code derived from it sit in one artifact and cannot quietly diverge. R38ET uses the pattern for its norm library: a norm is not entered until its formal reading parses and its declared scope lines up with the scopes of its neighbours. The point is not to turn law into a program, but to make one class of failure visible — a rule whose consequences cannot be computed from its text is a rule whose consequences are unknown, and unknown consequences are discovered by the people they hit.

**Git as the DAG ledger.** Every norm, delegation and revocation is a commit with an author, a parent, a timestamp and a signature; the history is content-addressed and can be rewritten only by rewriting every subsequent hash, which is detectable by anyone holding an earlier state. R38ET does not use a blockchain: the record need not be trustless, it needs to be attributable and inspectable, and a chain of signatures in a repository does that at a fraction of the cost.

## The Architecture

### The nine levels · L0–L8

The table below is one possible instantiation of the ladder as the world stands today; the tasks are examples, the structure is the mechanism.

| Level | Legislative Board | Executive Committee | Norm Hierarchy | Needs Guaranteed | Judicial Instance |
| :---: | :--- | :--- | :--- | :--- | :--- |
| L8 | Council Codex | Planetary Committee | Basic Human Rights — thinnest norm | Basic needs (food, water, shelter) | Constitutional Court |
| L7 | Syntax Consensus | Peace / Continental Coordination | Continental Accords | Health | Court of Appeal |
| L6 | National | Justice & Social Equity | Federal Law | Education | Administrative Court |
| L5 | Region | Transportation & Networks | State Acts | Safety | Criminal / Civil Court |
| L4 | District | Production & Infrastructure | Regional Statutes | Recognition | Administrative Tribunal |
| L3 | City Municipality | Housing, Health, Education Services | City Codes | Belonging | Lay Assessor Court |
| L2 | Citizen Office | Resource Distribution Workgroups | District Directives | Belonging | Neighbourhood Council |
| L1 | Plenum Council | Political Voice | Local Agreements — densest norm | Self-determination | Dialogue, no procedure |
| L0 | Human (no council) | — | Axiom: `human = true` · means — cannot fully say | Human rights — the floor | — |

[^nested]: **Nested enterprises.** Elinor Ostrom's eighth design principle (*Governing the Commons*, 1990) is not merely a precursor to the ladder — it *is* the ladder itself: decisions with consequences one level up are resolved by nesting rather than centralisation.
[^judiciary]: **Judiciary and graduated sanctions.** Dispute resolution appears at L1, but the framework currently has no separate judicial branch or theory of who may impose coercive, graduated sanctions (Ostrom's fifth principle). See [Open Questions](#open-questions) and `PHILOSOPHY.md`.

Read top-down, the ladder narrows from the human foundation at L0: the top row L8 carries the thinnest, most binding norm — basic human rights — and the lowest council row L1 the densest, most local one — local agreements. Each row relates a legislative board to its executive committee, its norm level, the need it guarantees, and its judicial instance.

A board arises by accession, not decree: at least two boards of the level below must join it, and it sends two delegates bound by an imperative mandate; its committee is mandated by the board, executes what the board decided, and can be recalled by it at any time. The norm hierarchy runs both ways: downward as *lex superior*, where lower norms must satisfy higher invariants, and upward as subsidiarity, where rules are made at the lowest competent level and whatever a level does not expressly claim falls downward by default. Jurisdiction follows affectedness, not rank: what is felt only in a neighbourhood belongs to the neighbourhood, and what crosses every border belongs to the Council Codex at L8. Hence the higher the level, the fewer its decisions: the Council Codex decides whether education is an inalienable right, while the Plenum Council at L1 decides whether a school is built.

The needs column inverts Maslow: basic needs sit at the top as the thinnest but most binding floor, so no level may let anyone fall below them. The judicial instances mirror the ladder from dialogue without procedure at the Plenum Council to a constitutional court at the Council Codex, leaving the question of graduated sanctions open.[^judiciary] Quorum follows reversibility: simple majority for reversible decisions, two thirds for half-reversible ones, unanimity for final ones. Cost is the level number — the rounds of handshake a decision must survive — and recall runs downward, every level being recallable by the level below that mandated it. Cadence is the one free parameter: roughly a week, month, quarter and year per stage, a claim about deliberation time rather than address arithmetic. Duty runs opposite to power: the lowest level must believe and report and may not check, the highest must find error and may not defer, so whoever may do most verifies least. The chain is lossy: each level translates what it receives into something more checkable and loses what cannot be checked, and no level has a duty to add — the framework's stated blind spot.

The committee domains map onto Doughnut Economics' social and ecological dimensions — housing, health, education, production, transportation, justice and planetary stewardship. Ostrom's eighth principle, nested enterprises, is the ladder itself: decisions with consequences one level up are resolved by nesting rather than centralisation.[^nested]

### Address space

Councils and committees together must fit into an address space. Today that is 29 bits for councils and committees, against 33 bits for humanity — about 8.59 billion people. These are parameters, not constants. A generation with a different population writes different numbers; the relationship between them does not change. With nine values L0–L8 — the human foundation plus eight council tiers — plena of 16 people and a branching factor of 16, the address space closes at a single council at the top. The nine is derived, not decreed.

In `sp0t_node`, this is implemented as:
- **`BoardIndex` (`BitVec<29>`):** Each board is adressed with a 29-bit integer (incrementing from `0x00000001` to `0x1FFFFFFF`).
- **`BoardTile` (0.01° grid cell):** The rounded coordinate a board publishes for map discovery. A tile is a container for any number of boards — in dense areas several councils share one. Coordinates are rounded to 0.01° on purpose: a board is findable, not traceable. No finer position is stored, and boards within a tile have no spatial order relative to each other.
- **`GhaShare` (`BitVec<33>`):** Each user is anchored to one `Board`, a 33-bit biocapacity tile (decrementing from `0x1FFFFFFFF` down to `0x000000001`), any number of Reticulum Ed25519 keys, and a 24-word BIP-39 `SeedPhrase`.
- **Git DAG (`/norms`, `/wot`):** Norm amendments and WoT attestations are signed with Reticulum Ed25519 keys, committed to the local Git repository, and synced via `rngit`.

### What R38ET mesh adds

The mesh layer adds three mechanisms that the existing technologies do not supply on their own.

**SAS commit-reveal handshake (face-to-face).** The primary goal of the face-to-face handshake is bot and sybil protection. The scheme binds a proof of physical presence to a commitment opened only later, checkable by others without exposing identity before the moment of use. It operates at two points in the lifecycle: (1) **admitting changes to the WoT-Graph** (i.e. adding or removing members, or moving to a different board), where an existing member attests in person that a node belongs to a real human, and (2) **ratifying council decisions**, where the co-chairs confirm and co-sign an adopted motion using the same face-to-face handshake. Creating one identity or ratifying a decision therefore costs a real physical act, and forging a thousand costs a thousand sequential acts where they can be seen. Proof of participation replaces the classical CAPTCHA: rather than gating access through perceptual tests that are increasingly solvable by machines and inaccessible to people with certain disabilities, R38ET uses the SAS handshake as the proof of presence, grounded in the mesh and the Web of Trust rather than in a centralised verification service.

**Web of Trust (WoT).** The first principle — one person, one voice — turns identity into the load-bearing element of the entire structure. A single forged neighbourhood node is a forged delegate on every level above it. The Web of Trust builds on the SAS handshake to fulfil two requirements: reject sybils — entities that claim to be persons in order to be counted twice — and make the delegation chain verifiable end to end, so that any participant can trace a delegate at L8 back through the councils that mandated them to the persons who mandated them. A chain verified only at its ends is not verified.

**NormLinter.** The NormLinter is strictly an assisting tool. It checks the deontological logic of a norm and flags a violation, failing closed — in doubt it reports the doubt rather than passing the norm. It never decides. Decisions are made by people only. If a council overrides a flagged violation, the override is recorded with the flag still attached and visible to everyone downstream. An automatic block would be a decision made by a system that no one elected and that no one can recall — exactly the technocratic enclosure the framework opposes.

## Open Questions

- **Graduated sanctions and coercion.** The order needs sanctions — Ostrom's fifth principle (*graduated sanctions*), boundary enforcement, and monitoring — but currently has no theory of who is entitled to impose them or how a separate judicial function operates across levels. A mandate from the affected does not answer this, because the person sanctioned is usually not the person who mandated. See [PHILOSOPHY.md](PHILOSOPHY.md#L343).
