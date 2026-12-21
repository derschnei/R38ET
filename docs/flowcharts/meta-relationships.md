# R38ET · Meta Chart: Human, Ledger, Mesh

Mermaid overview of the relationships between the three layers: **Human** (L0, one person
one voice), the **Git ledger** (`/wot`, `/norms`), and the **Reticulum/LXMF mesh**
(boards and committees).

```mermaid
flowchart TB
    subgraph HUM["Human · L0"]
        H["Human<br/>one person, one voice<br/>Reticulum Ed25519 identity"]
    end

    subgraph MESH["Mesh · Reticulum / LXMF"]
        RNS["Reticulum / LXMF transport<br/>store-and-forward · rngit sync"]
        BOARD["Board · Council<br/>OSM layer · BoardTile · RRC channel"]
        COMMITTEE["Committee<br/>mandated executive"]
    end

    subgraph LEDGER["Ledger · Git DAG"]
        WOT["/wot<br/>attestations · membership<br/>relocation · removal · deceased"]
        NORMS["/norms · level L1–L8<br/>norm amendments · delegation<br/>revocation · recall"]
    end

    %% Humans <-> Ledger
    H -->|"SAS handshake:<br/>admit / relocate / remove / deceased"| WOT
    H -->|"drafts · signs commits"| NORMS

    %% Humans <-> Mesh
    H -->|"is member of base · mandates upward"| BOARD
    BOARD -.->|"OSM coordinates · LXMF contact"| H

    %% Mesh internal
    BOARD -->|"mandates · recalls any time"| COMMITTEE
    COMMITTEE -->|"executes board decisions"| BOARD
    BOARD <-->|"LXMF · RRC channel"| RNS
    COMMITTEE <-->|"LXMF"| RNS

    %% Mesh <-> Ledger
    BOARD -->|"deliberates · co-chairs ratify via SAS"| NORMS
    NORMS -->|"norms bind decisions · recall runs downward"| BOARD
    COMMITTEE -.->|"attests (no address, no signature)"| NORMS
    WOT -->|"verified identities · delegation chain end-to-end"| NORMS

    %% Ledger <-> Mesh sync
    WOT <-->|"rngit sync"| RNS
    NORMS <-->|"rngit sync"| RNS

    %% Human relations
    linkStyle 0,1,2,3 stroke:#C9362B,stroke-width:2px,color:#C9362B

    %% Mesh relations
    linkStyle 4,5,6,7 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    %% Mesh <-> Ledger relations
    linkStyle 8,9,10,11 stroke:#0F6A38,stroke-width:2px,color:#0F6A38

    %% Sync over mesh
    linkStyle 12,13 stroke:#7C3AED,stroke-width:2px,color:#7C3AED

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.6px,color:#3B1A6E
    classDef wot fill:#E8F4F0,stroke:#0F766E,stroke-width:1.8px,color:#133A26
    classDef norms fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class H human
    class BOARD,RNS board
    class COMMITTEE committee
    class WOT wot
    class NORMS norms
```

**Relations**

- **Human ↔ Ledger:** a human signs commits with a Reticulum Ed25519 key. In `/wot`, two
  humans perform SAS-verified membership actions (admit, relocate, remove, report
  deceased). In `/norms`, humans draft and sign norm amendments, delegations,
  revocations and recalls.
- **Human ↔ Mesh:** humans are members of the base (L1) and mandate delegates upward to
  boards. Boards publish their coordinates on the OSM layer (`BoardTile`) and are
  reachable via LXMF or the deterministic RRC channel.
- **Board ↔ Committee:** a board mandates its committee, which executes board decisions
  and can be recalled by the board at any time. Committees attest to outcomes but hold
  no network address and no signature.
- **Mesh ↔ Ledger:** boards deliberate and co-chairs ratify adopted motions via the SAS
  handshake; `/norms` records the result and binds board decisions (lex superior, recall
  runs downward). Committees attach attestations without signature.
- **`/wot` → `/norms`:** the Web of Trust verifies identities and makes the delegation
  chain traceable end to end, from a delegate back to the persons who mandated them.
- **Ledger ↔ Mesh transport:** both Git repositories (`/wot`, `/norms`) are replicated
  over the Reticulum/LXMF mesh via `rngit`; replicas verify signatures and parent hashes
  independently.
