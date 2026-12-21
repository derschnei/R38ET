# R38ET · Web of Trust Join Process

Mermaid schema of the WoT join process: how a new human is discovered, verified face-to-face
via the SAS commit-reveal handshake, attested by an existing member, admitted through `/wot`,
and synced via `rngit`.

```mermaid
flowchart TD
    subgraph D["1 · Discovery and contact"]
        H["Candidate human<br/>Reticulum Ed25519 identity"]
        BOARD["Nearest board<br/>OSM layer · BoardTile · RRC channel"]
        MEMBER["Existing member<br/>(attestor)"]
    end

    subgraph SASG["2 · SAS commit-reveal handshake (face-to-face)"]
        COMMIT["Phase 1 · Commit<br/>SHA256(nonce : public key) + salt"]
        REVEAL{"Phase 2 · Reveal<br/>nonce matches commitment?"}
        COMPARE{"Phase 3 · Compare SAS<br/>same 6-digit code face-to-face?"}
    end

    subgraph ATG["3 · In-person attestation"]
        ATTEST["Attestation in person<br/>attestor != subject · BoardTile"]
        SIGN["Sign with Reticulum Ed25519 key"]
        VALID{"Valid attestation?<br/>non-self · signature present · non-duplicate"}
    end

    subgraph LED["4 · Admission and ledger (/wot)"]
        REC["Attestation record<br/>attestor · subject · timestamp · sas_hash · board_tile · signature"]
        COMMITWOT["Signed commit into /wot Git DAG"]
        DUP["Duplicate<br/>already admitted"]
        ADMIT["Progressive admission<br/>≥1 verified attestation → is_admitted = true"]
    end

    subgraph SY["5 · Sync and audit"]
        RSYNC["rngit sync /wot<br/>Reticulum / LXMF mesh"]
        VERIFY["Replica verification<br/>Ed25519 signatures · parent hashes · sas_hash"]
    end

    H -->|"locates nearest board<br/>OSM layer · BoardTile · RRC"| BOARD
    BOARD -->|"contact via LXMF<br/>arranges meeting"| MEMBER
    H -->|"meets in person"| COMMIT
    MEMBER -->|"meets in person"| COMMIT
    COMMIT --> REVEAL
    REVEAL -->|"no · abort / retry"| H
    REVEAL -->|"yes"| COMPARE
    COMPARE -->|"no · abort / retry"| H
    COMPARE -->|"yes · mutual authentication"| ATTEST
    ATTEST --> SIGN
    SIGN --> VALID
    VALID -->|"self / missing signature · reject"| H
    VALID -->|"duplicate"| DUP
    VALID -->|"valid"| REC
    DUP --> ADMIT
    REC --> COMMITWOT
    COMMITWOT --> ADMIT
    ADMIT --> RSYNC
    RSYNC --> VERIFY
    VERIFY -->|"converged"| ADMIT

    %% Later lifecycle changes re-enter the handshake
    ADMIT -.->|"relocation · board move · removal"| CHANGE["WoT graph change<br/>re-attest in person"]
    CHANGE -.->|"new SAS handshake"| COMMIT

    %% Abort / recall edges
    linkStyle 5,7,11 stroke:#C8641E,stroke-width:2px,color:#C8641E

    %% Main flow
    linkStyle 0,1,2,3,4,6,8,9,10,12,13,14,15,16,17,18,19 stroke:#2B6CB0,stroke-width:2px,color:#1D4ED8

    %% Lifecycle changes
    linkStyle 20,21 stroke:#7C3AED,stroke-width:1.8px,color:#7C3AED

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.6px,color:#3B1A6E
    classDef wot fill:#E8F4F0,stroke:#0F766E,stroke-width:1.8px,color:#133A26
    classDef norms fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class H,MEMBER human
    class BOARD board
    class COMMIT,REVEAL,COMPARE,ATTEST,SIGN,VALID,REC,DUP,ADMIT,VERIFY,CHANGE wot
    class COMMITWOT,RSYNC norms
```

**Roles**

- **Discovery and contact:** there is no application, account or server. The OSM layer publishes board coordinates and `BoardTile` anchors; the candidate contacts the nearest board/individual members via LXMF (or the deterministic `rrc/board/0x...` channel) and arranges a face-to-face meeting.
- **SAS commit-reveal handshake:** both parties commit to nonces and public keys, reveal them and check the commitments in constant time, then derive the same 6-digit SAS code and compare it face-to-face. A mismatch aborts and recalls the candidate to retry.
- **In-person attestation:** an existing member attests that the node belongs to a real human; self-attestation (`attestor == subject`), missing Reticulum Ed25519 signatures and invalid `BoardTile` values are rejected. A duplicate attestation returns the subject as already admitted.
- **Admission and ledger:** a single verified in-person attestation suffices for progressive admission (`is_admitted = true`). The signed attestation record (`attestor_hash`, `subject_hash`, `timestamp`, `sas_hash`, `board_tile`, `signature`) is committed to the `/wot` Git DAG. Committees are not part of admission; the WoT is maintained by existing members.
- **Sync and audit:** `rngit` replicates `/wot` over Reticulum/LXMF; replicas verify Ed25519 signatures, parent hashes and the salted SAS commitment hash independently.
- **Lifecycle:** relocation, board moves, removals and recalls are later WoT graph changes that require a fresh in-person SAS handshake; a deceased human frees the 33-bit `GhaTile` back to the planetary commons pool.
