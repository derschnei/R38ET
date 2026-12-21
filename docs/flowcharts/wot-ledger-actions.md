# R38ET · Web of Trust Ledger Actions via SAS Handshake

Mermaid schema of the actions at the top: what two users do in `/wot`, which confirmation
each action requires, and what is written to the WoT ledger.

```mermaid
flowchart TB
    subgraph ACT["Actions · top of the graph"]
        ADMIT["Admit / Attest<br/>A attests B as a real human"]
        RELOC["Relocate<br/>B joins / leaves a BoardTile"]
        REMOVE["Remove<br/>B exits the Web of Trust"]
        DECEASED["Deceased<br/>not a WoT ledger action"]
    end

    subgraph CONF["Confirmation required"]
        HS1["Simple A ↔ B SAS handshake<br/>commit · reveal · compare 6-digit code"]
        HS2["Board quorum + handshakes<br/>board confirms relocation in person"]
        HS3["Board quorum + handshakes<br/>board confirms removal in person"]
    end

    subgraph REC["What is written to /wot"]
        R1["Attestation record<br/>attestor · subject · timestamp<br/>sas_hash · board_tile · signature"]
        R2["Relocation record<br/>subject · from BoardTile → to BoardTile<br/>quorum attestations · signatures"]
        R3["Removal record<br/>subject · revoked attestations<br/>quorum attestations · signatures"]
    end

    VALID{"Valid record?<br/>non-self · signed · non-duplicate · valid BoardTile"}
    ABORT["Abort / recall<br/>no ledger entry"]

    subgraph LED["/wot · Git DAG"]
        COMMIT["Signed commit into /wot"]
        STATE["Canonical WoT state<br/>admitted · relocated · removed"]
    end

    subgraph SY["Sync and audit"]
        SYNC["rngit sync /wot<br/>Reticulum / LXMF mesh"]
        VERIFY["Replica verification<br/>Ed25519 signatures · parent hashes · sas_hash"]
    end

    GHA["GhaTile freed<br/>back to the planetary commons pool"]

    ADMIT --> HS1
    RELOC --> HS2
    REMOVE --> HS3
    HS1 --> R1
    HS2 --> R2
    HS3 --> R3
    R1 --> VALID
    R2 --> VALID
    R3 --> VALID
    VALID -->|"valid"| COMMIT
    VALID -->|"reject · self / unsigned / duplicate / invalid tile"| ABORT
    COMMIT --> STATE
    STATE --> SYNC
    SYNC --> VERIFY
    VERIFY -->|"converged"| STATE

    REMOVE -.-> GHA
    DECEASED -.->|"also frees the GhaTile"| GHA

    %% Actions and confirmations
    linkStyle 0,1,2 stroke:#C9362B,stroke-width:2px,color:#C9362B
    linkStyle 3,4,5 stroke:#2B6CB0,stroke-width:2px,color:#2B6CB0

    %% Record -> validation -> ledger -> sync
    linkStyle 6,7,8,9,10,11,12,13,14 stroke:#0F6A38,stroke-width:2px,color:#0F6A38

    %% GhaTile release
    linkStyle 15,16 stroke:#6B7280,stroke-width:2px,color:#6B7280

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.6px,color:#3B1A6E
    classDef wot fill:#E8F4F0,stroke:#0F766E,stroke-width:1.8px,color:#133A26
    classDef norms fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class ADMIT,RELOC,REMOVE,DECEASED human
    class HS2,HS3 board
    class HS1,R1,R2,R3,VALID,ABORT,STATE,VERIFY,GHA wot
    class COMMIT,SYNC norms
```

**Actions and required confirmation**

| Action | Confirmation | Written to `/wot` |
| :--- | :--- | :--- |
| **Admit / Attest** | Simple A ↔ B SAS handshake | Attestation record (attestor, subject, timestamp, `sas_hash`, `board_tile`, signature) |
| **Relocate** (join / leave `BoardTile`) | Board quorum + handshakes | Relocation record (subject, from → to `BoardTile`, quorum attestations, signatures) |
| **Remove** | Board quorum + handshakes | Removal record (subject, revoked attestations, quorum attestations, signatures) |
| **Deceased** | — not a WoT ledger action | Nothing in `/wot`; releases the `GhaTile` |

**Rules**

- **Admit / Attest:** an existing member attests a candidate in person with a simple A ↔ B
  SAS handshake. One verified non-self attestation suffices for progressive admission
  (`is_admitted = true`).
- **Relocate:** joining or leaving a `BoardTile` requires a board quorum plus the
  corresponding in-person SAS handshakes; the relocation is recorded as a signed commit
  in the `/wot` DAG.
- **Remove:** removal requires a board quorum plus handshakes; the signed removal record
  revokes the subject's attestations and ends admission.
- **Deceased:** not written to `/wot`. Both remove and deceased free the human's `GhaTile`
  back to the planetary commons pool.
- **Validation and ledger:** self-attestation (`attestor == subject`), missing Reticulum
  Ed25519 signatures, duplicate records and invalid `BoardTile` values are rejected and
  recalled without a ledger entry. Valid records become signed commits in `/wot`;
  replicas verify signatures, parent hashes and `sas_hash` and converge via `rngit` over
  Reticulum/LXMF.
