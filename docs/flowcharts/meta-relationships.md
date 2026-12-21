# R38ET · Meta Chart: Organs, Seats and Operations

Distilled Mermaid overview: where a human can sit, the co-chair cascade from L1 to L8,
what each organ does, and which ledger entries the operations produce.

```mermaid
flowchart TB
    H["Human · L0<br/>one person, one voice · Reticulum Ed25519 identity<br/>ops: sit in organs · draft / sign commits · SAS WoT actions"]

    L1["L1 · Plenum Council — Board<br/>seat: all citizens<br/>ops: deliberate · decide · propose norm amendment<br/>mandate delegates · recall committee"]

    BOARDS["Boards L2–L8 · co-chair cascade<br/>L2 Citizen Office ← L1 co-chairs<br/>L3 City Municipality ← L2 co-chairs<br/>L4 District ← L3 co-chairs<br/>L5 Region ← L4 co-chairs<br/>L6 National ← L5 co-chairs<br/>L7 Syntax Consensus ← L6 co-chairs<br/>L8 Council Codex ← L7 co-chairs<br/>ops: deliberate · decide · co-sign via SAS · mandate · recall"]

    COMMITTEE["Committee · L=n — Organ<br/>seat: humans mandated by their board<br/>ops: prepare options · execute board decision<br/>attest (no address, no signature) · report outcome"]

    WOT["/wot · Ledger<br/>attestations · membership · relocation · removal · deceased<br/>sync: rngit over Reticulum / LXMF"]
    NORMS["/norms · Ledger · level L1–L8<br/>norm amendments · delegation · revocation · recall<br/>lex superior ↓ · subsidiarity ↑ · sync: rngit over Reticulum / LXMF"]

    %% Human -> organs and ledger
    H -->|"sits in"| L1
    H -->|"serves in · mandated by board"| COMMITTEE
    H -.->|"SAS handshake: admit / relocate / remove / deceased"| WOT
    H -->|"drafts · signs commits"| NORMS

    %% Co-chair cascade and organ operations
    L1 -->|"L1 co-chairs sit in L2 → cascade to L8"| BOARDS
    BOARDS -->|"each board mandates / recalls its L=n committee"| COMMITTEE
    BOARDS -->|"each board L2–L8: decision co-signed by co-chairs via SAS"| NORMS
    L1 -->|"decision co-signed by co-chairs via SAS"| NORMS
    COMMITTEE -.->|"attestation (no address, no signature)"| NORMS
    WOT -->|"verified identities · delegation chain end-to-end"| NORMS

    %% Human
    linkStyle 0,1,2,3 stroke:#C9362B,stroke-width:2px,color:#C9362B

    %% Organ cascade and organ relations
    linkStyle 4,5 stroke:#0F6A38,stroke-width:2px,color:#0F6A38

    %% Norms relations
    linkStyle 6,7,8 stroke:#7C3AED,stroke-width:2px,color:#7C3AED

    %% WoT relation
    linkStyle 9 stroke:#C8641E,stroke-width:2px,color:#C8641E

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26
    classDef committee fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef wot fill:#FFF3E2,stroke:#C8641E,stroke-width:1.8px,color:#7A3E00
    classDef norms fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.8px,color:#3B1A6E

    class H human
    class L1,BOARDS board
    class COMMITTEE committee
    class WOT wot
    class NORMS norms
```

**Note on tables**

Mermaid flowcharts have no native table syntax. A single node with `<br/>` rows is the
portable way to list the levels (works on GitHub and in every Mermaid renderer). Raw HTML
`<table>` inside a node only renders with `htmlLabels: true` and permissive
`securityLevel`, which GitHub's renderer does not allow — so the cascade is kept as rows
inside `BOARDS`; a real table belongs in Markdown outside the chart if needed.

**Seats**

- **Board · L1:** Plenum Council — all citizens sit directly.
- **Co-chair · L≥2:** the co-chairs of level L(n) take the seats in the board of level
  L(n+1); the L7 co-chairs sit in the L8 Council Codex.
- **Committee · L=n:** domain committees at every level, mandated by their board.

**Operations**

- **Board / co-chairs:** deliberate, decide, propose norm amendments, mandate delegates,
  mandate or recall the committee, and co-sign decisions via the SAS handshake.
- **Committee:** prepares options, executes board decisions, attests to outcomes without
  address or signature, and reports back to its board.
- **Human:** sits in organs, drafts and signs commits, and performs the SAS-verified
  `/wot` actions (admit, relocate, remove, report deceased).
- **Ledger:** board decisions and committee attestations enter `/norms`; `/wot` verifies
  identities and keeps the delegation chain traceable; both ledgers sync via `rngit` over
  Reticulum/LXMF.
