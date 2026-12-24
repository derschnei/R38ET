# Concept — The Mechanism of R38ET

*A framework of principles, not a blueprint*

## Theoretical Foundations

- **What do we want?** → **Safe and Just Space** — Doughnut Economics: social foundation inside ecological ceiling.
- **How can we organize?** → **R38ET mesh** — Ostrom's 8 principles: nested enterprises as the ladder.
- **Why do we want it?** → **Kelsen: law derived from law** — *lex superior* and the fundamental right at L8.

## Existing Technologies

R38ET builds on three existing technologies:

- **Reticulum and LXMF** — Reticulum is a cryptography-based mesh stack that runs over any medium, and LXMF adds store-and-forward messages addressed to destination hashes rather than servers. Together they let R38ET assemblies deliberate without a central operator or a functioning state.
- **Catala** — A legal DSL that transliterates statutory prose into executable form so text and formal reading stay in one artifact. R38ET uses `catala check` to make scope conflicts and unknown consequences visible before a norm enters the library, never to let the tool decide.
- **Git as the DAG ledger** — A content-addressed commit graph whose signed records carry author, parent and timestamp, making any rewrite detectable. R38ET stores `/norms` and `/wot` as signed Git DAGs: attributable and inspectable, without blockchain trustlessness.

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

### Mesh mechanisms

**SAS commit-reveal handshake (face-to-face).** The handshake binds proof of physical presence to a commitment opened only later, giving bot and sybil protection.

```mermaid
sequenceDiagram
    autonumber
    participant A as Human A
    participant B as Human B

    A->>B: SAS commitment · SHA256(nonce_a : pubkey_a)
    B->>A: SAS commitment · SHA256(nonce_b : pubkey_b)
    A->>B: reveal nonce_a
    B->>A: reveal nonce_b
    A->>A: verify commitment · compute 6-digit code
    B->>B: verify commitment · compute 6-digit code
    A->>B: compare SAS code in person
    B->>A: confirm 6-digit code matches
    Note over A,B: both derive the same sas_hash = sha256(sas_code : sas_salt)
```

### Address space

Councils and committees together must fit into an address space. Today that is 29 bits for councils and committees, against 33 bits for humanity — about 8.59 billion people. These are parameters, not constants. A generation with a different population writes different numbers; the relationship between them does not change. With 8 levels, plena of 16 people and a branching factor of 16, the address space closes at a single council at the top. The eight is derived, not decreed.

In `sp0t_node`, this is implemented as:
- **`BoardIndex` (`BitVec<29>`):** Each board is assigned a 29-bit integer as its ledger address (incrementing from `0x00000001` to `0x1FFFFFFF`).
- **`BoardTile` (H3 cell index):** The rounded location a board publishes for map discovery — a single 15-hex-character H3 cell index that encodes both the cell and its resolution (zoom). A tile is a container for any number of boards — in dense areas several councils share one. The resolution is fixed per board level: L1 uses resolution 8 (~1 km, ~0.01° across), L2 resolution 7, L3 resolution 6, L4 resolution 4, L5 resolution 2, L6 resolution 1. Boards at L7 and L8 have no H3 tile; they publish only exact coordinates. On the discovery layer a board is findable, not traceable: L1 publishes only the tile, while L2+ boards additionally publish exact coordinates (see README). No finer position is stored for L1, and boards within a tile have no spatial order relative to each other.
- **`GhaShare` (`BitVec<33>`):** Each user is anchored to one `Board`, a 33-bit biocapacity tile (decrementing from `0x1FFFFFFFF` down to `0x000000001`), any number of Reticulum Ed25519 keys, and a 24-word BIP-39 `SeedPhrase`.
- **Git DAG (`/norms`, `/wot`):** Norm amendments and WoT attestations are signed with Reticulum Ed25519 keys, committed to the local Git repository, and synced via `rngit`.

### What R38ET mesh adds

The mesh layer adds three mechanisms that the existing technologies do not supply on their own.

**SAS commit-reveal handshake (face-to-face).** The primary goal of the face-to-face handshake is bot and sybil protection. The scheme binds a proof of physical presence to a commitment opened only later, checkable by others without exposing identity before the moment of use. It operates at two points in the lifecycle: (1) **admitting changes to the WoT-Graph** (i.e. adding or removing members, or moving to a different board), where an existing member attests in person that a node belongs to a real human, and (2) **ratifying council decisions**, where the co-chairs confirm and co-sign an adopted motion using the same face-to-face handshake. Creating one identity or ratifying a decision therefore costs a real physical act, and forging a thousand costs a thousand sequential acts where they can be seen. Proof of participation replaces the classical CAPTCHA: rather than gating access through perceptual tests that are increasingly solvable by machines and inaccessible to people with certain disabilities, R38ET uses the SAS handshake as the proof of presence, grounded in the mesh and the Web of Trust rather than in a centralised verification service.

**Web of Trust (WoT).** The first principle — one person, one voice — turns identity into the load-bearing element of the entire structure. A single forged neighbourhood node is a forged delegate on every level above it. The Web of Trust builds on the SAS handshake to fulfil two requirements: reject sybils — entities that claim to be persons in order to be counted twice — and make the delegation chain verifiable end to end, so that any participant can trace a delegate at level 8 back through the councils that mandated them to the persons who mandated them. A chain verified only at its ends is not verified.

**NormLinter.** The NormLinter is strictly an assisting tool. It checks the deontological logic of a norm and flags a violation, failing closed — in doubt it reports the doubt rather than passing the norm. It never decides. Decisions are made by people only. If a council overrides a flagged violation, the override is recorded with the flag still attached and visible to everyone downstream. An automatic block would be a decision made by a system that no one elected and that no one can recall — exactly the technocratic enclosure the framework opposes.

