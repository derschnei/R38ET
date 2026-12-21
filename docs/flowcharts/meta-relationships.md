# R38ET · Meta Chart: Organs, Seats and Operations

Distilled Mermaid overview: where a human can sit, the co-chair cascade from L1 to L8,
and the operations of each organ as arrows to their target elements.

```mermaid
flowchart TB
    H["Human · L0<br/>one person, one voice · Reticulum Ed25519 identity"]

    L1["L1 · Plenum Council — Board"]

    BOARDS["Boards<br/>L2 Citizen Office<br/>L3 City Municipality<br/>L4 District<br/>L5 Region<br/>L6 National<br/>L7 Syntax Consensus<br/>L8 Council Codex"]

    COMMITTEE["Committee · L=n<br/>domain committees"]

    WOT["/wot · Ledger<br/>attestations · membership · relocation · removal · deceased<br/>sync: rngit over Reticulum / LXMF"]
    NORMS["/norms · Ledger · level L1–L8<br/>norm amendments · delegation · revocation · recall<br/>lex superior ↓ · subsidiarity ↑ · sync: rngit over Reticulum / LXMF"]

    %% Human -> organs and ledger
    H -->|"sits in (all citizens)"| L1
    H -->|"serves in · mandated by board"| COMMITTEE
    H -.->|"SAS handshake: admit / relocate / remove / deceased"| WOT
    H -->|"drafts · signs commits"| NORMS

    %% Cascade and organ operations
    L1 -->|"L1 co-chairs sit in L2 → cascade to L8"| BOARDS
    L1 <-->|"mandates / recalls ⇄ prepares options · executes · reports"| COMMITTEE
    BOARDS <-->|"mandates / recalls ⇄ prepares options · executes · reports"| COMMITTEE
    L1 -->|"deliberates · decides · proposes norm · co-signs via SAS"| NORMS
    BOARDS -->|"deliberates · decides · co-signs via SAS"| NORMS
    COMMITTEE -.->|"attests (no address, no signature)"| NORMS
    WOT -->|"verified identities · delegation chain end-to-end"| NORMS

    %% Human
    linkStyle 0,1,2,3 stroke:#C9362B,stroke-width:2px,color:#C9362B

    %% Board cascade
    linkStyle 4 stroke:#0F6A38,stroke-width:2px,color:#0F6A38

    %% Board <-> committee
    linkStyle 5,6 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    %% Norms
    linkStyle 7,8,9 stroke:#7C3AED,stroke-width:2px,color:#7C3AED

    %% WoT -> norms
    linkStyle 10 stroke:#C8641E,stroke-width:2px,color:#C8641E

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

Mermaid flowcharts have no native table syntax; the level list is kept as plain rows
inside one node with `<br/>`, which renders on GitHub and in every Mermaid renderer. Raw
HTML `<table>` inside a node is not portable.

**Seats**

- **Board · L1:** Plenum Council — all citizens sit directly.
- **Co-chair · L≥2:** the co-chairs of level L(n) take the seats in the board of level
  L(n+1); the L7 co-chairs sit in the L8 Council Codex.
- **Committee · L=n:** domain committees at every level, mandated by their board.

**Operations**

- **Board / co-chairs:** deliberate, decide, propose norm amendments, co-sign decisions
  via the SAS handshake, mandate delegates upward, and mandate or recall the committee.
- **Committee:** prepares options, executes board decisions, reports outcomes, and attests
  in `/norms` without address or signature.
- **Human:** sits in organs, drafts and signs commits, and performs the SAS-verified
  `/wot` actions (admit, relocate, remove, report deceased).
- **Ledger:** board decisions and committee attestations enter `/norms`; `/wot` verifies
  identities and keeps the delegation chain traceable; both ledgers sync via `rngit` over
  Reticulum/LXMF.
