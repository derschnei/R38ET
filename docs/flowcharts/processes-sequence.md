# R38ET · Process Sequence Overview

Compact sequence-diagram view of the core R38ET processes with concrete architecture
variables from `schemas/governance.json` and `src/sp0t_node.py`: join WoT, join board,
become co-chair, join committee, propose norm, and recall / leave.

```mermaid
sequenceDiagram
    autonumber
    participant H as Human · identity_hash
    participant M as Existing member · attestor_hash
    participant B as Board · board_tile (L1–L8)
    participant C as Committee · L=n
    participant W as /wot · WoTAttestation
    participant N as /norms · NormRecord

    rect rgb(255, 243, 226)
        Note over H,W: 1 · Join WoT — SASHandshake + WoTAttestation
        H->>M: request attestation · identity_hash (ReticulumIdentityHash, 32 hex)
        M->>H: commitment = SHA256(nonce_a : pub_key_a) + salt
        H->>M: commitment = SHA256(nonce_b : pub_key_b) + salt
        M->>H: reveal nonce_a · pub_key_a
        H->>M: reveal nonce_b · pub_key_b
        Note over H,M: verify_nonce_commitment (constant time) · mutual SAS = SHA256(sorted pub_key_a/b + nonce_a/b) mod 1_000_000 → sas_code (6 digits)
        M->>H: compare sas_code face-to-face (mismatch → abort / retry)
        H->>M: confirm match
        M->>W: add_attestation: attestor_hash · subject_hash · timestamp · sas_hash = sha256(sas_code : sas_salt) · board_tile · signature (Ed25519 hex)
        W->>W: reject attestor_hash == subject_hash · empty signature · invalid board_tile (BoardTile 0..0x1FFFFFFF) · duplicate
        W-->>H: is_admitted = true · attestation_count = 1+ · entry in wot/attestations.json
    end

    rect rgb(233, 245, 236)
        Note over H,W: 2 · Join board (BoardTile)
        H->>B: request to join board_tile · identity_hash · current board_tile
        B->>H: in-person SAS handshakes with board members (attestor_hash · sas_hash)
        B->>B: board quorum (51% reversible / 2/3 half-reversible / 100% final) · validate new_board_tile 0..0x1FFFFFFF
        B->>W: relocation attestation: subject_hash · board_tile = new_board_tile · sas_hash · timestamp · signature
        W-->>H: HumanRecord.board_tile = new_board_tile · gha_tile anchored (1..0x1FFFFFFFF) · board_tile_hex · rrc_channel rrc/board/0x...
    end

    rect rgb(234, 242, 251)
        Note over H,N: 3 · Become co-chair (L(n) → seat in L(n+1))
        H->>B: stand for co-chair · identity_hash · level L(n)
        W-->>B: verify identity_hash · verified delegation chain
        B->>H: call vote · cadence · quorum rule
        H->>B: vote
        B->>B: quorum reached · elect co-chairs · parent_hash
        B->>N: delegation commit (imperative mandate) · author_hash · timestamp · signature · parent_hash
        B->>H: co-chair mandate
        Note over H,B: co-chairs of L(n) sit in board L(n+1) with its board_tile → cascade to L8
    end

    rect rgb(243, 238, 251)
        Note over H,B: 4 · Join committee (L=n)
        H->>C: query / volunteer · identity_hash · domain committee
        C-->>B: request mandate
        B->>C: mandate seat · instruct · level L(n)
        C-->>H: seat confirmed · mandate
        B->>N: delegation commit · author_hash · parent_hash · timestamp · signature
        Note over B,C: board may recall committee any time · recall commit runs downward
    end

    rect rgb(253, 237, 233)
        Note over H,N: 5 · Propose norm
        H->>H: draft text · level ∈ {L1..L8} (L1 Local Agreements … L8 Basic Human Rights)
        opt optional validation
            H->>H: run_catala_check · NormLinter flag (conflict flag → recall to author_hash)
        end
        H->>N: proposal branch · signed draft commits: author_hash · parent_hash · timestamp · signature
        H->>B: proposal transport · norm_hash · level
        B->>B: deliberate · quorum (51% / 2/3 / 100%) · co-chair SAS co-signature
        B->>N: NormRecord: level · norm_hash · text · author_hash · timestamp · signature + merge commit
        N-->>B: canonical HEAD · parent_hash · lex superior ↓ / subsidiarity ↑
        C-->>N: attest outcome (no address, no signature) · flag visible downstream
    end

    rect rgb(240, 240, 240)
        Note over H,W: 6 · Recall / leave
        B->>C: recall committee member · quorum
        B->>N: recall commit · author_hash · parent_hash · timestamp · signature
        H->>W: remove / relocate leave: board quorum + handshakes · attestor_hash · subject_hash · sas_hash · board_tile · signature
        W-->>H: status ACTIVE · admission revoked on remove / board_tile changed on relocate · gha_tile freed on remove
    end

    Note over W,N: rngit sync over Reticulum / LXMF · replicas verify signature · parent_hash · sas_hash
```

**Variables used**

| Variable | Source | Meaning / range |
| :--- | :--- | :--- |
| `identity_hash`, `attestor_hash`, `subject_hash`, `author_hash` | `ReticulumIdentityHash` | 16-byte Reticulum identity hash, 32 hex chars |
| `board_tile`, `new_board_tile` | `BoardTile` | 29-bit BitVec, `0..0x1FFFFFFF` (`536870911`), bottom-up |
| `board_tile_hex`, `rrc_channel` | `config/board.json` | spatial pointer + deterministic RRC channel `rrc/board/0x...` |
| `gha_tile` | `GhaTile` | 33-bit biocapacity share, `1..0x1FFFFFFFF` (`8589934591`), top-down |
| `status`, `created_at` | `HumanRecord` | `ACTIVE`; registration timestamp (Lex Prior tie-breaker) |
| `nonce_a`, `nonce_b`, `pub_key_a`, `pub_key_b` | `SASHandshake` | commit-reveal nonces and public keys; sorted for symmetric SAS |
| `commitment` | `SASHandshake.make_nonce_commitment` | `SHA256(nonce : pub_key_hex)`, verified in constant time |
| `sas_code`, `sas_salt`, `sas_hash` | `SASHandshake` / `WoTAttestation` | 6-digit code, salt, `sha256(sas_code:sas_salt)` |
| `signature` | `WoTAttestation` / `NormRecord` | hex-encoded Reticulum Ed25519 signature |
| `timestamp`, `parent_hash` | `WoTAttestation` / `NormRecord` | Unix time; parent commit hash in the Git DAG |
| `is_admitted`, `attestation_count` | `WoTManager` | progressive admission: ≥1 verified attestation → `true` |
| `level`, `norm_hash`, `text` | `NormRecord` | norm level `L1..L8`, content hash, plain text |

**Process notes**

1. **Join WoT:** A ↔ B SAS commit-reveal handshake; `sas_hash` is salted, attestation signed
   with `attestor_hash`'s Ed25519 key; `/wot` confirms `is_admitted = true`.
2. **Join board:** joining a `BoardTile` requires board quorum plus in-person handshakes;
   the relocation record updates `HumanRecord.board_tile` and anchors `gha_tile`.
3. **Become co-chair:** board vote, delegation commit with imperative mandate, co-chairs of
   L(n) take seats in board L(n+1) up to L8.
4. **Join committee:** human queries a domain committee, board mandates the seat and
   instructs it; recall is always possible and commits downward.
5. **Propose norm:** draft at `level` L1–L8, optional `catala` / NormLinter validation
   (flag recalls to `author_hash`), proposal branch, deliberation, co-chair SAS co-signature,
   `NormRecord` + merge commit into `/norms`; committee attests without address/signature.
6. **Recall / leave:** recall commits run downward; remove/relocate leave uses board quorum
   plus handshakes and updates or revokes admission; remove frees the `gha_tile`.
