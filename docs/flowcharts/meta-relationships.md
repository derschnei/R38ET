# R38ET · Meta Chart: Organs, Seats and Operations

Distilled Mermaid overview: where a human can sit, how the co-chair cascade ascends
from L1 to L8, what each organ does, and which ledger entries the operations produce.

```mermaid
flowchart TB
    H["Human · L0<br/>one person, one voice · Reticulum Ed25519 identity<br/>ops: sit in organs · draft / sign commits · SAS WoT actions"]

    L1["L1 · Plenum Council — Board<br/>seat: all citizens<br/>ops: deliberate · decide · propose norm amendment<br/>mandate delegates · recall committee"]
    L2["L2 · Citizen Office — Board<br/>seat: L1 co-chairs<br/>ops: deliberate · decide · co-sign via SAS<br/>mandate delegates · recall committee"]
    L3["L3 · City Municipality — Board<br/>seat: L2 co-chairs<br/>ops: deliberate · decide · co-sign via SAS<br/>mandate delegates · recall committee"]
    L4["L4 · District — Board<br/>seat: L3 co-chairs<br/>ops: deliberate · decide · co-sign via SAS<br/>mandate delegates · recall committee"]
    L5["L5 · Region — Board<br/>seat: L4 co-chairs<br/>ops: deliberate · decide · co-sign via SAS<br/>mandate delegates · recall committee"]
    L6["L6 · National — Board<br/>seat: L5 co-chairs<br/>ops: deliberate · decide · co-sign via SAS<br/>mandate delegates · recall committee"]
    L7["L7 · Syntax Consensus — Board<br/>seat: L6 co-chairs<br/>ops: deliberate · decide · co-sign via SAS<br/>mandate delegates · recall committee"]
    L8["L8 · Council Codex — Board<br/>seat: L7 co-chairs<br/>ops: deliberate · decide · co-sign via SAS<br/>mandate delegates · recall committee"]

    COMMITTEE["Committee · L=n — Organ<br/>seat: humans mandated by their board<br/>ops: prepare options · execute board decision<br/>attest (no address, no signature) · report outcome"]

    WOT["/wot · Ledger<br/>attestations · membership · relocation · removal · deceased<br/>sync: rngit over Reticulum / LXMF"]
    NORMS["/norms · Ledger · level L1–L8<br/>norm amendments · delegation · revocation · recall<br/>lex superior ↓ · subsidiarity ↑ · sync: rngit over Reticulum / LXMF"]

    %% Human -> organs and ledger
    H -->|"sits in"| L1
    H -->|"serves in · mandated by board"| COMMITTEE
    H -.->|"SAS handshake: admit / relocate / remove / deceased"| WOT
    H -->|"drafts · signs commits"| NORMS

    %% Co-chair cascade L1 -> L2 -> ... -> L8
    L1 -->|"L1 co-chairs sit in L2"| L2
    L2 -->|"L2 co-chairs sit in L3"| L3
    L3 -->|"L3 co-chairs sit in L4"| L4
    L4 -->|"L4 co-chairs sit in L5"| L5
    L5 -->|"L5 co-chairs sit in L6"| L6
    L6 -->|"L6 co-chairs sit in L7"| L7
    L7 -->|"L7 co-chairs sit in L8"| L8

    %% Organ operations -> organs and ledger
    L1 -->|"each board mandates / recalls its L=n committee"| COMMITTEE
    L1 -->|"each board L1–L8: decision co-signed by co-chairs via SAS"| NORMS
    COMMITTEE -.->|"attestation (no address, no signature)"| NORMS
    WOT -->|"verified identities · delegation chain end-to-end"| NORMS

    %% Human
    linkStyle 0,1,2,3 stroke:#C9362B,stroke-width:2px,color:#C9362B

    %% Organ cascade and organ relations
    linkStyle 4,5,6,7,8,9,10,11 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    %% Ledger relations
    linkStyle 12,13,14 stroke:#0F6A38,stroke-width:2px,color:#0F6A38

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef organ fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef ledger fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class H human
    class L1,L2,L3,L4,L5,L6,L7,L8,COMMITTEE organ
    class WOT,NORMS ledger
```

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
