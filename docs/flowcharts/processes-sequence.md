# R38ET · Process Sequence Overview

Compact sequence view of the core R38ET processes as operations on two append-only Git
ledgers: read from and append to `/wot` and `/norms`.

```mermaid
sequenceDiagram
    autonumber
    participant H as Human A
    participant M as Human B
    participant B as Board
    participant C as Committee
    participant W as /wot
    participant N as /norms

    rect rgb(255, 243, 226)
        Note over H,W: 1 · Join WoT
        H->>M: request attestation · identity_hash
        M->>H: SAS commitment · commitment
        H->>M: SAS commitment · commitment
        M->>H: reveal nonce · nonce_a
        H->>M: reveal nonce · nonce_b
        M->>H: compare code · sas_code
        M->>W: append signed attestation · attestor_hash, sas_hash
        W-->>H: confirmation · is_admitted
    end

    rect rgb(233, 245, 236)
        Note over H,W: 2 · Join board
        H->>B: request relocation · board_tile
        B->>H: SAS handshakes · sas_hash
        B->>B: board quorum · new_board_tile
        B->>W: append signed relocation · subject_hash, signature
        W-->>H: updated record · board_tile, gha_tile
    end

    rect rgb(234, 242, 251)
        Note over H,N: 3 · Become co-chair
        H->>B: stand for election · identity_hash
        B->>H: call vote · level
        H->>B: vote · mandate
        B->>N: append delegation commit · author_hash, parent_hash
        B->>H: mandate co-chair
        Note over H,B: co-chairs of L(n) sit in L(n+1)
    end

    rect rgb(243, 238, 251)
        Note over H,B: 4 · Join committee
        H->>C: request seat · identity_hash
        C-->>B: request mandate
        B->>C: mandate seat · level
        B->>N: append delegation commit · signature, parent_hash
        Note over B,C: recall at any time
    end

    rect rgb(253, 237, 233)
        Note over H,N: 5 · Propose norm
        H->>N: read current norms · level, norm_hash
        N-->>H: parent norm · parent_hash
        H->>H: draft norm · text, level
        opt optional validation
            H->>N: read higher norms · level
            N-->>H: norm text · norm_hash
            H->>H: catala · NormLinter · conflict flag
        end
        H->>B: propose branch · norm_hash, parent_hash
        B->>H: call vote · quorum
        H->>B: vote
        B->>N: append decision commit · author_hash, signature
        N-->>B: canonical HEAD · lex superior
        C-->>N: append outcome attestation · no signature
    end

    rect rgb(240, 240, 240)
        Note over H,W: 6 · Recall / leave
        B->>C: recall committee · quorum
        B->>N: append recall commit · parent_hash, signature
        H->>W: append relocation / removal · board_tile, sas_hash
        W-->>H: availability · is_admitted, gha_tile
    end

    Note over W,N: sync · rngit · signature, parent_hash
```

**Variables**

- **Identity and attestation:** `identity_hash`, `attestor_hash`, `subject_hash`, `author_hash`,
  `signature`; `WoTAttestation` fields `timestamp`, `sas_hash`, `board_tile`.
- **SAS handshake:** `commitment = SHA256(nonce : pub_key_hex)`, `nonce_a` / `nonce_b`,
  `sas_code` (6 digits), `sas_hash = sha256(sas_code:sas_salt)`.
- **Spatial and lifecycle:** `board_tile` (`0..0x1FFFFFFF`), `gha_tile` (`1..0x1FFFFFFFF`),
  `is_admitted`, `attestation_count`; `HumanRecord.status` and `created_at`.
- **Norms:** `NormRecord` fields `level` (`L1..L8`), `text`, `norm_hash`, `author_hash`,
  `timestamp`, `parent_hash`, `signature`; `canonical HEAD`, `conflict flag`.
