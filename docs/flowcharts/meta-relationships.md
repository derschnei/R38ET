# R38ET · Meta Chart: Organs, Seats and Operations

Distilled Mermaid overview: where a human can sit (board at L1, co-chair at L≥2,
committee at L=n), what each organ may do, and which ledger commits those operations
produce.

```mermaid
flowchart TB
    subgraph HUM["Human · L0"]
        H["Human<br/>one person, one voice<br/>Reticulum Ed25519 identity"]
    end

    subgraph ORG["Organs · where a human can sit"]
        BOARD1["Board · L1<br/>Plenum Council · all citizens sit"]
        COCHAIR["Co-chair · L≥2<br/>elected / mandated delegate seat"]
        COMMITTEE["Committee · L=n<br/>domain committee at each level"]
    end

    subgraph CAS["Cascade · co-chairs ascend one level"]
        C1["L1 co-chairs<br/>mandated by the Plenum Council"]
        C2["Board · L2 Citizen Office<br/>seat: L1 co-chairs"]
        C3["Board · L3 City Municipality<br/>seat: L2 co-chairs"]
        C4["Board · L4 District<br/>seat: L3 co-chairs"]
        C5["Board · L5 Region<br/>seat: L4 co-chairs"]
        C6["Board · L6 National<br/>seat: L5 co-chairs"]
        C7["Board · L7 Syntax Consensus<br/>seat: L6 co-chairs"]
        C8["Board · L8 Council Codex<br/>seat: L7 co-chairs"]
    end

    subgraph OPS["Operations organs can perform"]
        B_OPS["Board operations<br/>deliberate · decide · propose norms<br/>mandate delegates · recall committee"]
        C_OPS["Co-chair operations<br/>confirm adopted motion<br/>SAS handshake ratification"]
        K_OPS["Committee operations<br/>execute board decision · prepare options<br/>attest without signature · report"]
    end

    subgraph LEDGER["Ledger · Git DAG"]
        WOT["/wot<br/>attestations · membership<br/>relocation · removal · deceased"]
        NORMS["/norms · level L1–L8<br/>norm amendments · delegation<br/>revocation · recall"]
    end

    subgraph MESH["Mesh · Reticulum / LXMF"]
        RNS["Reticulum / LXMF transport<br/>rngit sync"]
    end

    %% Human -> organs and ledger
    H -->|"sits in"| BOARD1
    H -->|"elected / mandated as"| COCHAIR
    H -->|"serves in"| COMMITTEE
    H -->|"SAS handshake:<br/>admit / relocate / remove / deceased"| WOT
    H -->|"drafts · signs commits"| NORMS

    %% Organs -> their operations
    BOARD1 --> B_OPS
    COCHAIR --> C_OPS
    COMMITTEE --> K_OPS

    %% Operations -> ledger and reporting
    BOARD1 -->|"mandates · recalls any time"| COMMITTEE
    B_OPS -->|"signed decision commit"| NORMS
    C_OPS -->|"SAS co-signature"| NORMS
    K_OPS -.->|"attestation (no address, no signature)"| NORMS
    K_OPS -.->|"outcome report"| BOARD1
    WOT -->|"verified identities · delegation chain end-to-end"| NORMS

    %% Ledger <-> Mesh sync
    WOT <-->|"rngit sync"| RNS
    NORMS <-->|"rngit sync"| RNS

    %% Cascade: co-chairs from L(n) sit in board L(n+1)
    BOARD1 -->|"elects / mandates"| C1
    C1 -->|"L1 co-chairs sit in L2"| C2
    C2 -->|"L2 co-chairs sit in L3"| C3
    C3 -->|"L3 co-chairs sit in L4"| C4
    C4 -->|"L4 co-chairs sit in L5"| C5
    C5 -->|"L5 co-chairs sit in L6"| C6
    C6 -->|"L6 co-chairs sit in L7"| C7
    C7 -->|"L7 co-chairs sit in L8"| C8
    COCHAIR -.->|"seat in boards L2–L8"| C2

    %% Human relations
    linkStyle 0,1,2,3,4 stroke:#C9362B,stroke-width:2px,color:#C9362B

    %% Board / co-chair relations
    linkStyle 5,6,8,9,10 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    %% Committee relations
    linkStyle 7,11,12 stroke:#7C3AED,stroke-width:2px,color:#7C3AED

    %% Ledger relation
    linkStyle 13 stroke:#0F6A38,stroke-width:2px,color:#0F6A38

    %% Sync over mesh
    linkStyle 14,15 stroke:#0F766E,stroke-width:2px,color:#0F766E

    %% Cascade of co-chairs
    linkStyle 16,17,18,19,20,21,22,23,24 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.6px,color:#3B1A6E
    classDef wot fill:#E8F4F0,stroke:#0F766E,stroke-width:1.8px,color:#133A26
    classDef norms fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class H human
    class BOARD1,COCHAIR,B_OPS,C_OPS board
    class C1,C2,C3,C4,C5,C6,C7,C8 board
    class COMMITTEE,K_OPS committee
    class WOT wot
    class NORMS norms
    class RNS board
```

**Seats · where a human can sit**

- **Board · L1:** the Plenum Council; every citizen sits directly (no separate delegate seat).
- **Co-chair · L≥2:** elected / mandated delegate seats on higher boards; co-chairs
  confirm adopted motions and co-sign them via the SAS handshake.
- **Cascade:** the L1 Plenum Council elects/mandates its co-chairs, who sit in the L2
  board; the L2 co-chairs sit in L3, and so on up to the L8 Council Codex, whose seats
  are held by the L7 co-chairs.
- **Committee · L=n:** domain committees at every level (housing, health, education,
  infrastructure, planetary stewardship, …); committee members are mandated by their board.

**Operations**

- **Board:** deliberates, decides, proposes norm amendments, mandates delegates upward,
  and mandates or recalls its committee at any time.
- **Co-chair:** confirms and co-signs an adopted motion with the face-to-face SAS
  handshake — the only way a decision enters `/norms`.
- **Committee:** prepares options, executes board decisions, reports outcomes to its
  board, and attests to outcomes in `/norms` without network address or signature.
- **Human:** sits in organs, drafts and signs commits, and performs the SAS-verified
  `/wot` actions (admit, relocate, remove, report deceased).

**Ledger and mesh**

- Board and co-chair operations produce signed commits in `/norms`; the norm records
  carry their level L1–L8 (`lex superior` downward, subsidiarity upward).
- `/wot` verifies identities and keeps the delegation chain traceable end to end.
- Both repositories are replicated over the Reticulum/LXMF mesh via `rngit`.
