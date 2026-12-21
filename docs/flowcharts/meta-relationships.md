# R38ET · Meta Chart: Organs, Seats and Operations

Distilled Mermaid overview: where a human can sit, the co-chair cascade from L1 to L8,
and how the elements interact through bidirectional operations (propose / respond,
mandate / advise, query / answer, …).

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

    %% Human interactions
    H <-->|"propose · vote · mandate (sits in L1) ⇄ decide · report · recall"| BOARD
    H <-->|"serve · query ⇄ advise · prepare options · report"| COMMITTEE
    H <-->|"attest · relocate · remove (SAS) ⇄ verify identity · confirm admission"| WOT
    H <-->|"propose · sign · ratify ⇄ query · response · bind"| NORMS

    %% Organ interactions
    BOARD <-->|"mandate · instruct · recall ⇄ advise · execute · report"| COMMITTEE
    BOARD <-->|"deliberate · decide · co-sign via SAS ⇄ record · bind (lex superior)"| NORMS
    BOARD <-->|"query identity & mandate ⇄ verified delegation chain"| WOT
    COMMITTEE <-->|"attest (no signature) · report ⇄ read · respond"| NORMS
    WOT <-->|"verified identities · delegation chain ⇄ delegation / revocation commits"| NORMS

    %% Human edges
    linkStyle 0,1,2,3 stroke:#C9362B,stroke-width:2px,color:#C9362B

    %% Board <-> committee
    linkStyle 4 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    %% Norms interactions
    linkStyle 5,7 stroke:#7C3AED,stroke-width:2px,color:#7C3AED

    %% WoT interactions
    linkStyle 6,8 stroke:#C8641E,stroke-width:2px,color:#C8641E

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

**Bidirectional operations**

- **Human ↔ Board:** propose, vote and mandate upward; the board decides, reports back
  and can recall downward.
- **Human ↔ Committee:** serve in or query the committee; the committee advises, prepares
  options and reports outcomes.
- **Human ↔ `/wot`:** attest, relocate or remove via SAS handshake; the ledger verifies
  identity and confirms admission.
- **Human ↔ `/norms`:** propose, sign and ratify; the ledger answers queries, returns
  responses and binds through norms.
- **Board ↔ Committee:** mandate, instruct and recall; the committee advises, executes
  and reports.
- **Board ↔ `/norms`:** deliberate, decide and co-sign via SAS; the ledger records and
  binds decisions (*lex superior*).
- **Board ↔ `/wot`:** query identity and mandate; the ledger returns the verified
  delegation chain.
- **Committee ↔ `/norms`:** attest (without signature) and report; the ledger is read and
  responds.
- **`/wot` ↔ `/norms`:** verified identities and delegation chain flow into norms;
  delegation and revocation commits flow back.
