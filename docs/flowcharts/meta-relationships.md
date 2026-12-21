# R38ET · Meta Chart: Organs, Seats and Operations

Distilled Mermaid overview: where a human can sit, the co-chair cascade from L1 to L8,
and how the elements interact through paired calls and responses (propose → call vote,
mandate → advise, query → verify, …).

```mermaid
flowchart TB
    subgraph HUMAN["Human"]
        H["L0 · Human<br/>one person, one voice · Reticulum Ed25519 identity"]
    end

    subgraph BOARDS["Boards · co-chair cascade L(n) → L(n+1)"]
        BOARD["L1 Plenum Council<br/>L2 Citizen Office<br/>L3 City Municipality<br/>L4 District<br/>L5 Region<br/>L6 National<br/>L7 Syntax Consensus<br/>L8 Council Codex"]
    end

    subgraph COMMITTEEG["Committee"]
        COMMITTEE["Committee · L=n<br/>domain committees"]
    end

    subgraph WOTG["/wot · Ledger"]
        WOT["attestations · membership<br/>relocation · removal<br/>sync: rngit over Reticulum / LXMF"]
    end

    subgraph NORMSG["/norms · Ledger · level L1–L8"]
        NORMS["norm amendments · delegation<br/>revocation · recall<br/>lex superior ↓ · subsidiarity ↑<br/>sync: rngit over Reticulum / LXMF"]
    end

    %% Human <-> Board
    H -->|"propose · vote · mandate · sit in L1"| BOARD
    BOARD -->|"call vote · decide · report · recall"| H

    %% Human <-> Committee
    H -->|"serve · query"| COMMITTEE
    COMMITTEE -->|"advise · prepare options · report"| H

    %% Human <-> /wot
    H -->|"attest · relocate · remove (SAS)"| WOT
    WOT -->|"verify identity · confirm admission"| H

    %% Human <-> /norms
    H -->|"propose · sign · ratify"| NORMS
    NORMS -->|"answer query · bind"| H

    %% Board <-> Committee
    BOARD -->|"mandate · instruct · recall"| COMMITTEE
    COMMITTEE -->|"advise · execute · report"| BOARD

    %% Board <-> /norms
    BOARD -->|"deliberate · decide · co-sign via SAS"| NORMS
    NORMS -->|"record · bind (lex superior)"| BOARD

    %% Board <-> /wot
    BOARD -->|"query identity & mandate"| WOT
    WOT -->|"verified delegation chain"| BOARD

    %% Committee <-> /norms
    COMMITTEE -->|"attest (no signature) · report"| NORMS
    NORMS -->|"read · respond"| COMMITTEE

    %% /wot <-> /norms
    WOT -->|"verified identities · delegation chain"| NORMS
    NORMS -->|"delegation / revocation commits"| WOT

    %% Human edges
    linkStyle 0,1,2,3,4,5,6,7 stroke:#C9362B,stroke-width:2px,color:#C9362B

    %% Board <-> committee
    linkStyle 8,9 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    %% Norms interactions
    linkStyle 10,11,14,15 stroke:#7C3AED,stroke-width:2px,color:#7C3AED

    %% WoT interactions
    linkStyle 12,13,16,17 stroke:#C8641E,stroke-width:2px,color:#C8641E

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26
    classDef committee fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef wot fill:#FFF3E2,stroke:#C8641E,stroke-width:1.8px,color:#7A3E00
    classDef norms fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.8px,color:#3B1A6E

    class H human
    class BOARD board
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

**Paired operations**

- **Human → Board / Board → Human:** propose, vote, mandate, sit in L1 → call vote,
  decide, report, recall.
- **Human → Committee / Committee → Human:** serve, query → advise, prepare options,
  report.
- **Human → `/wot` / `/wot` → Human:** attest, relocate, remove via SAS → verify identity,
  confirm admission.
- **Human → `/norms` / `/norms` → Human:** propose, sign, ratify → answer query, bind.
- **Board → Committee / Committee → Board:** mandate, instruct, recall → advise, execute,
  report.
- **Board → `/norms` / `/norms` → Board:** deliberate, decide, co-sign via SAS → record,
  bind (*lex superior*).
- **Board → `/wot` / `/wot` → Board:** query identity and mandate → verified delegation
  chain.
- **Committee → `/norms` / `/norms` → Committee:** attest (without signature), report →
  read, respond.
- **`/wot` → `/norms` / `/norms` → `/wot`:** verified identities and delegation chain →
  delegation and revocation commits.
