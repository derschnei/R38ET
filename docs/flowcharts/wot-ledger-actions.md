# R38ET · Web of Trust Ledger Actions via SAS Handshake

Mermaid schema of the actions two humans can perform together in the `/wot` Git ledger
after completing a face-to-face SAS commit-reveal handshake: **admit** a new member,
**relocate** a member to another board, **remove / revoke** a member, or **report a
deceased** member. Every action is a signed commit in the WoT DAG, synced via `rngit`.

```mermaid
flowchart TD
    subgraph U["Participants · two humans"]
        A["Human A<br/>existing member · Reticulum Ed25519 identity"]
        B["Human B<br/>candidate · relocating member · member to be removed"]
    end

    subgraph SASG["Shared prerequisite · SAS commit-reveal handshake (face-to-face)"]
        C1["Phase 1 · Commit<br/>both send SHA256(nonce : public key) + salt"]
        C2{"Phase 2 · Reveal<br/>commitments match?"}
        C3{"Phase 3 · Compare SAS<br/>same 6-digit code face-to-face?"}
    end

    ABORT["Abort / recall<br/>no ledger entry"]

    subgraph ACT["WoT ledger actions (/wot) · both users choose one"]
        PICK{"Which action?<br/>agreed in person"}
        ADMIT_ACT["Action 1 · Admit new member<br/>B joins the Web of Trust"]
        RELOC_ACT["Action 2 · Relocate / board move<br/>B moves to a new BoardTile"]
        BOARD["Target board<br/>OSM layer · BoardTile"]
        REMOVE_ACT["Action 3 · Remove / revoke member<br/>B exits the Web of Trust"]
        DEATH_ACT["Action 4 · Report deceased<br/>B's GhaTile returns to the commons pool"]
    end

    subgraph RECG["Signed record and ledger commit"]
        REC["WoT record<br/>attestor · subject · timestamp · sas_hash · board_tile · signature"]
        CHK{"Valid?<br/>non-self · signed · non-duplicate · valid BoardTile"}
        COMMIT["Signed action commit into /wot Git DAG"]
        STATE["Canonical WoT state<br/>admitted · relocated · removed · deceased"]
    end

    subgraph SY["Sync and audit"]
        SYNC["rngit sync /wot<br/>Reticulum / LXMF mesh"]
        VERIFY["Replica verification<br/>Ed25519 signatures · parent hashes · sas_hash"]
    end

    A --> C1
    B --> C1
    C1 --> C2
    C2 -->|"no"| ABORT
    C2 -->|"yes"| C3
    C3 -->|"no"| ABORT
    C3 -->|"yes · mutual authentication"| PICK

    PICK -->|"admit"| ADMIT_ACT
    PICK -->|"relocate"| RELOC_ACT
    PICK -->|"remove"| REMOVE_ACT
    PICK -->|"deceased"| DEATH_ACT

    ADMIT_ACT --> REC
    RELOC_ACT --> BOARD
    BOARD --> REC
    REMOVE_ACT --> REC
    DEATH_ACT --> REC

    REC --> CHK
    CHK -->|"reject · self / unsigned / duplicate / invalid tile"| ABORT
    CHK -->|"valid"| COMMIT
    COMMIT --> STATE
    STATE --> SYNC
    SYNC --> VERIFY
    VERIFY -->|"converged"| STATE

    ABORT -->|"retry with new handshake"| C1

    %% Abort / recall edges
    linkStyle 3,5,17,23 stroke:#C8641E,stroke-width:2px,color:#C8641E

    %% Action branches
    linkStyle 7,11 stroke:#0F6A38,stroke-width:2px,color:#0F6A38
    linkStyle 8,12,13 stroke:#0F766E,stroke-width:2px,color:#0F766E
    linkStyle 9,14 stroke:#9F1239,stroke-width:2px,color:#9F1239
    linkStyle 10,15 stroke:#6B7280,stroke-width:2px,color:#6B7280

    %% Handshake, validation, merge, sync
    linkStyle 0,1,2,4,6,16,18,19,20,21,22 stroke:#2B6CB0,stroke-width:2px,color:#1D4ED8

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.6px,color:#3B1A6E
    classDef wot fill:#E8F4F0,stroke:#0F766E,stroke-width:1.8px,color:#133A26
    classDef norms fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class A,B,PICK human
    class BOARD board
    class C1,C2,C3,ADMIT_ACT,RELOC_ACT,REMOVE_ACT,DEATH_ACT,REC,CHK,STATE,VERIFY,ABORT wot
    class COMMIT,SYNC norms
```

**Shared prerequisite — SAS handshake**

Both users run the same face-to-face commit-reveal handshake regardless of the action:
commit `SHA256(nonce : public_key)` with a salt, reveal and check the commitments in
constant time, then derive and compare the same 6-digit SAS code. A mismatch or failed
check aborts; **no record enters the ledger without a valid handshake**.

**Actions in the `/wot` ledger**

- **Action 1 · Admit new member:** an existing member (A) attests a candidate (B) in
  person. One verified non-self attestation suffices for progressive admission
  (`is_admitted = true`); the signed attestation record is committed to `/wot`.
- **Action 2 · Relocate / board move:** a member (B) moves to a new `BoardTile`; after a
  fresh in-person handshake the new board location is recorded as a signed commit in
  the DAG (relocations are history, not nested arrays).
- **Action 3 · Remove / revoke member:** both users confirm removal after the handshake;
  a signed removal commit ends B's admission and revokes standing attestations.
- **Action 4 · Report deceased:** a member attests in person that B has died; a signed
  commit marks the record `DECEASED` and frees the 33-bit `GhaTile` back to the planetary
  commons pool.

**Record, validation and sync**

- **Validation:** self-attestation (`attestor == subject`), missing Reticulum Ed25519
  signatures, duplicate records and invalid `BoardTile` values are rejected and recall
  both users to a new handshake.
- **Ledger:** the signed action commit enters the `/wot` Git DAG and determines the
  canonical WoT state (admitted, relocated, removed or deceased). Committees are not
  part of WoT actions; the graph is maintained by existing members only.
- **Sync and audit:** `rngit` replicates `/wot` over Reticulum/LXMF; replicas verify
  Ed25519 signatures, parent hashes and the salted SAS commitment hash independently.
- **Recall:** a deceased human's `GhaTile` is released; delegation/recall in councils is
  separate from the `/wot` ledger.
