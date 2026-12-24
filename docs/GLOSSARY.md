# Glossary — Terms of R38ET Mesh

Definitions of every term used in the documentation, the runtime `src/sp0t_node.py` and the schemas `schemas/r38et.schema.json` and `schemas/governance.json`. Each entry states what the term is and, where useful, where it lives. For the full architecture see [CONCEPT](CONCEPT.md); for how the mechanisms work see [MECHANISMS](MECHANISMS.md); for the technologies behind them see [INTEGRATIONS](INTEGRATIONS.md).

## Core concepts

### R38ET mesh
The complete network layer proposed by R38ET: Reticulum/LXMF transport, the Web of Trust and the Norm Ledger. It runs serverless over any physical medium and requires no central operator, account or functioning state. The runtime implementation is `sp0t_node` (`src/sp0t_node.py`).

### sp0t_node
The Python runtime and protocol engine in `src/sp0t_node.py` (pre-alpha). It validates spatial addresses, implements the SAS handshake, manages WoT attestations and human lifecycle records, resolves the local Reticulum identity and runs `catala check` on norm files. See [MECHANISMS](MECHANISMS.md) and [INTEGRATIONS](INTEGRATIONS.md).

### Human
A person, always at level 0 of the nested architecture, represented by a Reticulum identity hash. A human is anchored to one board and holds one `GhaTile`; a human may hold several mandates in different boards and committees at the same time. `Human` is a projection computed from attestations, mandates and boards — never a stored ledger payload.

### Board
A legislative council at one level L1–L8 (Neighborhood Board, District Bureau, City Council, … see the table in [CONCEPT](CONCEPT.md#nested-enterprises)). Each board has one `BoardIndex`, a name, a set of embedded `Committee`s and, at levels 1–6, a `BoardTile`; boards at levels 2–8 also carry exact coordinates (L1 must not). Stored in the ledger at `/boards/<level>/BoardL<level>.json`.

### Level (L1–L8)
The position of a board, norm or mandate in the nested hierarchy. L1 is the neighbourhood, densest and most local; L8 is the global assembly and the thinnest, most binding norm (basic human rights). Humans are level 0. Board levels 1–6 have an H3 tile; levels 7–8 have none.

### Committee
An executive body of a board, defined by a `Domain` and embedded in `Board.committees`. Its level is inherited from the parent board and not stored separately. Committee membership is expressed by mandates in `/wot/mandates.jsonl` targeting the parent board's index and the committee's domain.

### Mandate
The relationship binding a human (`identity_hash`) to a board or committee, with a `role`, `board_index` and `since` timestamp; optionally `valid_until`. Stored in `/wot/mandates.jsonl`, not embedded in the board. A recall is represented by a newer ledger state in which the mandate is absent.

### Recall
Withdrawing a mandate. There is no separate recall record: the ledger simply receives a newer state without the mandate. See `Mandate`.

## Spatial tiles and addresses

### BoardIndex
The 29-bit ledger address of a board (`BitVec<29>`, integer `0..536870911`). `0` is reserved for the development/test index; `1..0x1FFFFFFF` are allocated incrementing bottom-up. Validated by `SpatialTileValidator.validate_board_index`. Defined as `BoardIndex` in both schemas.

### BoardTile
A single H3 cell index written as a 15-character hex string, used on the OSM discovery layer: *findable, not traceable*. The index encodes both the cell and its resolution (zoom) in its second hex digit; no separate resolution field exists. A tile is a container for any number of boards, and boards within a tile have no spatial order relative to each other. The resolution follows the board level:

| Board level | H3 resolution | Approximate tile width |
| :---: | :---: | :--- |
| L1 | 8 | ~1 km (~0.01°) |
| L2 | 7 | — |
| L3 | 6 | — |
| L4 | 4 | — |
| L5 | 2 | — |
| L6 | 1 | — |
| L7, L8 | none | no H3 tile; exact coordinates only |

At L1 the tile is the only published location (no exact coordinates are stored). Validated by `SpatialTileValidator.validate_board_tile`; the encoded resolution is read by `SpatialTileValidator.h3_resolution` and must match `BOARD_LEVEL_RESOLUTION`.

### GhaTile
A 33-bit global biocapacity tile (`BitVec<33>`, integer `1..8589934591`), allocated decrementing top-down from `0x1FFFFFFFF` to `1`. It is a property of a living human; on death it is released back to the ecological pool. Collisions after merging disconnected mesh partitions are resolved by *Lex Prior* in `HumanLifecycleManager.resolve_gha_collisions`. Validated by `SpatialTileValidator.validate_gha_tile`.

### ExactCoord
Exact decimal coordinates `{ "lat", "lon" }` in degrees. They are required for boards at level 2 and above (public institutions) and forbidden at level 1 (neighbourhood boards publish only a `BoardTile`).

### Lex Prior
The deterministic tie-breaker for `GhaTile` collisions when two disconnected parts of the mesh merge: among records claiming the same tile, the earliest `created_at` (tie-broken by `identity_hash`) keeps it, and later claimants are re-indexed to the next free tile.

## Web of Trust and the SAS handshake

### Web of Trust (WoT)
The admission and delegation structure built on the first principle, one person, one voice. It rejects sybils — entities claiming to be persons to be counted twice — and makes every delegation chain verifiable end to end: a delegate at L8 traces back through the mandating councils to the persons who mandated them. See [MECHANISMS](MECHANISMS.md#web-of-trust) and `WoTManager`.

### Attestation (WoTAttestation)
A record that an existing member (`attestor_hash`) met a subject (`subject_hash`) in person and performed the SAS handshake with them, thereby vouching for them as a real human. Attestations live in the `/wot` attestation chain; their payloads are `WoTAttestation` objects. Self-attestation is forbidden. In the runtime they are held in `wot/attestations.json` (a local transition store) by `WoTManager.add_attestation`.

### Progressive Admission
The admission rule implemented in `WoTManager`: a subject is considered admitted (`is_admitted`) as soon as at least one verified, non-self attestation exists for them. Every additional attestation increases the count (`get_attestation_count`).

### Sybil
A false identity claiming to be a person in order to be counted more than once, and thereby to gain more voice or forge delegates. The Web of Trust and the face-to-face handshake are designed to make sybils costly and visible.

### SAS (Short Authentication String)
The short code (6 digits in this implementation) that two people compare face to face to confirm they share the same keys and nonces, defeating a man-in-the-middle. See [MECHANISMS](MECHANISMS.md#sas-commit-reveal-handshake).

### SAS commit-reveal handshake
The face-to-face protocol that proves physical presence and binds it to a cryptographic commitment opened only later. It works in three phases: (1) each side sends `SHA256(nonce : pubkey)`; (2) each reveals its nonce and the other verifies it against the commitment; (3) both derive the same 6-digit SAS code from both public keys and nonces and compare it in person. The scheme is implemented in `SASHandshake`. It is used at two points: admitting changes to the Web of Trust (adding/removing members, moving to another board) and ratifying council decisions.

### sas_code
The 6-digit SAS value compared in person, generated by `SASHandshake.generate_code` for stand-alone use or derived symmetrically for two participants by `SASHandshake.derive_mutual_sas(keys, nonces)` (the SHA-256 over both keys and both nonces, sorted and reduced modulo 1,000,000).

### sas_salt
A random salt used when committing the SAS code: the stored commitment is `SHA256(sas_code : sas_salt)` so that the short code cannot be recovered by brute force from the commitment alone. Produced by `SASHandshake.commit_sas`; verified in constant time by `SASHandshake.verify_sas`.

### sas_hash (SASHash)
The stored commitment to the handshake, `SHA256(sas_code:sas_salt)`, 64 hex characters. It is a field of `WoTAttestation` and is computed by `WoTManager.add_attestation` from the supplied code and salt.

## Norm Ledger and Catala

### Norm Ledger
The `/norms` Git repository (levels L1–L8) in which norms are stored as signed, content-addressed commits. Amendments and replacements follow Git history; the ledger has no separate metadata envelope. The norm hierarchy runs from L1 (local agreements, densest) to L8 (basic human rights, thinnest and most binding). Synced via `rngit` (target, see [INTEGRATIONS](INTEGRATIONS.md)); validation uses `catala check`.

### Norm Axiom (NormAxiom)
A formulated norm that is stated rather than derived, stored under `/norms/<level>/Norm§<level>.<...>.json` with `level`, `title` and `text` (Markdown including the embedded Catala block).

### Norm Derivation (NormDerivation)
A norm derived from existing norms: like a `NormAxiom` but with a non-empty `derives_from` list naming the norms it derives from. Stored under `/norms/<level>/Norm§<level>.<...>.json`.

### NormRecord
The governance-schema record for a norm amendment: `level` (`NormLevel`), `norm_hash` (content hash of the norm text), `text`, `author_hash`, `timestamp`, optional `parent_hash` (parent in the `/norms` Git DAG) and `signature` (Ed25519 by the author's RNS key).

### NormLinter
A planned, separate deontological checker for norms. It is strictly assistive: it flags violations, failing closed — in doubt it reports the doubt rather than passing — but it never decides. A council may override a flagged violation; the override is recorded with the flag still attached and visible downstream.

### Catala
An existing legal DSL that keeps statutory prose and its executable formal reading in one artifact. R38ET embeds Catala blocks in norm text and runs `catala check` (via `run_catala_check`) before a norm enters the ledger. See [INTEGRATIONS](INTEGRATIONS.md#catala).

## Integrations and runtime

### Reticulum (RNS)
The cryptography-based mesh networking stack R38ET runs on, independent of physical medium. It provides the `ReticulumIdentityHash` identities and key material used for signing attestations and norm commits. The runtime resolves the local identity through `ReticulumIdentityResolver.get_local_identity_hash`, which fails closed (refuses to start) if `rns` is missing or `rnsd` is unreachable. See [INTEGRATIONS](INTEGRATIONS.md#reticulum-rns-and-lxmf).

### LXMF
The store-and-forward messaging layer on Reticulum. Messages are addressed by destination hash, not by a server, which lets assemblies deliberate without an operator or a functioning state.

### Reticulum identity hash
A 16-byte, 32-hex-character truncated SHA-256 hash of a Reticulum identity (`ReticulumIdentityHash`). It is the `identity_hash` / `subject_hash` / `attestor_hash` / `author_hash` / `delegate_hash` appearing throughout the schemas. Keys stay local to the Reticulum identity and are never hardcoded in Git or the schema; a human may hold additional Reticulum Ed25519 keys and a 24-word BIP-39 seed phrase as local wallet details.

### rngit
The planned Git-based synchronisation tool for the distributed `/norms` and `/wot` DAG repositories. The runtime today writes WoT state to the local transition store `wot/attestations.json`; syncing through `rngit` is the target design. See [INTEGRATIONS](INTEGRATIONS.md#rngit-and-the-git-dag).

### Git DAG
A Git commit graph used as a ledger: content-addressed, with each signed commit carrying author, parent and timestamp so that any rewrite is detectable. R38ET stores `/norms` and `/wot` as signed Git DAGs and relies on attribution and inspectability, without blockchain-style trustlessness. The governance schema models a record as `Commit`.

### `wot/attestations.json`
The local transition store for attestations in the current runtime: a JSON file `{ "attestations": [ … ] }` read and written by `WoTManager` (`load_state`, `save_state`). It is not yet the `/wot` Git ledger.

### `catala check`
The command run by `run_catala_check` (CLI: `sp0t_node.py check-norm <file>`). If the file is missing or `catala` returns non-zero or times out, the check fails. Current caveat: if the `catala` binary is not installed, the CLI check is skipped and reported as success (*fail-open*); the NormLinter is intended to close this gap.

### `sp0t_node` CLI commands
`start` and `status` (resolve the local Reticulum identity and show the attestation count), `sas` (generate/commit a code, or derive the mutual code from keys and nonces), `attest` (add a WoT attestation) and `check-norm` (run `catala check` on a file).

## Data model fields

Field definitions below follow `schemas/r38et.schema.json` (consolidated payload model) and `schemas/governance.json` (compact governance model). Field names are identical across both where not noted.

### Primitive field types

| Type | Value / rules | Description |
| :--- | :--- | :--- |
| `ReticulumIdentityHash` | string, `^[0-9a-fA-F]{32}$` | A 16-byte Reticulum truncated SHA-256 identity hash (32 hex characters). |
| `SASHash` | string, `^[0-9a-fA-F]{64}$` | Salted SAS commitment hash `sha256(sas_code:sas_salt)`, proof of the in-person handshake. |
| `BoardIndex` | integer `0..536870911` | 29-bit board address; `0` development/test, `1..0x1FFFFFFF` incrementing bottom-up. |
| `BoardTile` | string, `^8[0-9a-fA-F]{14}$` (per level: `^88…` L1, `^87…` L2, `^86…` L3, `^84…` L4, `^82…` L5, `^81…` L6) | H3 cell index for map discovery; resolution encoded in the index and fixed per level; no tile at L7/L8. |
| `GhaTile` | integer `1..8589934591` | 33-bit global biocapacity tile (`0x1FFFFFFFF` down to `1`), decrementing top-down. |
| `Timestamp` | integer, minimum 0 | Unix timestamp in seconds (UTC). |
| `ExactCoord` | object `{ lat, lon }` | `lat`: number −90..90, `lon`: number −180..180, decimal degrees. Required for boards level ≥ 2, forbidden at level 1. |
| `Domain` | enum | Committee domain, one of: `Political Voice`, `Resource Distribution Workgroups`, `Housing, Health, Education Services`, `Production & Infrastructure`, `Transportation & Networks`, `Justice & Social Equity`, `Peace / Continental Coordination`, `Planetary Committee` (L1–L8). |
| `Role` | enum | Mandate role: `co_chair` (imperative mandate to a seat in the target board L(n+1)), `committee_member` (parent board + committee `domain`), `l1_member` (L1 board). |
| `HumanStatus` | enum `ACTIVE`, `INACTIVE` | Lifecycle state in the governance schema; `INACTIVE` releases the `GhaTile` to the ecological pool. |
| `NormLevel` | enum `L1`–`L8` | Norm hierarchy level; `L1` local agreements (densest), `L8` basic human rights (thinnest, most binding). |

### Board

Consolidated record in `r38et.schema.json`; stored at `/boards/<level>/BoardL<level>.json`, each commit a complete record.

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `index` | `BoardIndex` | yes | Ledger address of the board. |
| `level` | integer 1–8 | yes | Board level L1..L8. |
| `tile` | `BoardTile` | L1–L6 | H3 tile; required for levels 1–6 with the level's resolution, forbidden for levels 7 and 8. |
| `exact_coords` | `ExactCoord` | L2–L8 | Exact coordinates; required for level ≥ 2, forbidden for level 1. |
| `name` | string, min length 1 | yes | Display name of the board. |
| `committees` | array of `Committee` | yes | Embedded domain committees of the board. |

The governance schema models a lighter **Board aggregate**: `index` (`BoardIndex`, required), `tile` (`BoardTile`, optional), `committee` (`Committee`, optional) and `mandates` (array of `Mandate`).

### Committee

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `domain` | `Domain` | yes | Domain of the committee; its level is inherited from the parent board. |

Governance schema: `Committee` has only `board_index` (`BoardIndex`, required), the board the committee is mandated by.

### Mandate

Consolidated `Mandate` (in `/wot/mandates.jsonl`):

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `role` | `Role` | yes | Mandate role (`co_chair`, `committee_member`, `l1_member`). |
| `identity_hash` | `ReticulumIdentityHash` | yes | The mandated human. |
| `board_index` | `BoardIndex` | yes | Board the mandate attaches to: L1 board for `l1_member`, target seat board for `co_chair`, parent board for `committee_member`. |
| `domain` | `Domain` | for `committee_member` | Committee domain within `board_index`; required for `committee_member` and not allowed for other roles. |
| `since` | `Timestamp` | yes | Time the mandate was granted. |
| `valid_until` | `Timestamp` | no | Optional term limit; recall is a newer ledger state without the mandate. |

Governance schema `Mandate` (imperative mandate binding a delegate to a board): `delegate_hash` (`ReticulumIdentityHash`, required) and `board_index` (`BoardIndex`, required).

### WoTAttestation

Consolidated payload `WoTAttestation` (in `/wot/attestation_chain.jsonl`); signature author and commit timestamp live outside this payload:

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `subject_hash` | `ReticulumIdentityHash` | yes | The person being admitted. |
| `sas_hash` | `SASHash` | yes | Proof of the in-person SAS handshake. |
| `board_index` | `BoardIndex` | yes | The receiving board. |
| `board_tile` | `BoardTile` | yes | The H3 meeting tile. |

Governance schema `WoTAttestation` (full record): `attestor_hash` (`ReticulumIdentityHash`, required), `subject_hash` (`ReticulumIdentityHash`, required), `timestamp` (integer, required), `sas_hash` (string, required), `board_index` (`BoardIndex`, required), `signature` (string, required — hex-encoded Ed25519 signature by the attestor's RNS identity key). The runtime store `wot/attestations.json` writes exactly these fields via `WoTManager.add_attestation`.

### NormAxiom and NormDerivation

`NormAxiom` (`/norms/<level>/Norm§<level>.<...>.json`):

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `level` | integer 1–8 | yes | Validity level L1..L8. |
| `title` | string, min length 1 | yes | Norm title / heading. |
| `text` | string, min length 1 | yes | Norm text as Markdown including the embedded Catala block. |

`NormDerivation` has the same fields plus `derives_from` (array of non-empty strings, min 1 item, required): references to existing norms from which the norm is derived (for example a title or canonical norm path).

### Human (projection)

`Human` in `r38et.schema.json` is computed from attestations, mandates and boards and never stored as a ledger payload:

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `identity_hash` | `ReticulumIdentityHash` | yes | The human's Reticulum identity. |
| `gha_tile` | `GhaTile` | yes | Their biocapacity tile. |
| `level` | constant `0` | yes | Humans are always level 0. |
| `display_name` | string | no | Optional display name. |
| `mandate_refs` | array of strings | no | Derived references to mandates held by this human (e.g. `l1_member@board:1`). |

### HumanRecord (governance schema)

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `identity_hash` | `ReticulumIdentityHash` | yes | The Reticulum identity representing this living human. |
| `board_index` | `BoardIndex` | yes | The board the human is anchored to. |
| `gha_tile` | `GhaTile` | yes | The human's biocapacity tile. |
| `status` | `HumanStatus` | yes | `ACTIVE` or `INACTIVE`; `INACTIVE` frees the `GhaTile`. |
| `created_at` | integer | yes | Unix timestamp of initial registration; used for Lex Prior collision resolution. |
| `deceased_at` | integer or null | no | Timestamp of death; set by `HumanLifecycleManager.mark_deceased`. |

### NormRecord (governance schema)

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `level` | `NormLevel` | yes | Norm hierarchy level. |
| `norm_hash` | string | yes | Content-addressed hash of the norm text. |
| `text` | string | yes | Plain-text norm or amendment. |
| `author_hash` | `ReticulumIdentityHash` | yes | Author of the norm amendment. |
| `timestamp` | integer | yes | Time of the record. |
| `parent_hash` | string or null | no | Parent commit hash in the `/norms` Git DAG. |
| `signature` | string | yes | Hex-encoded Ed25519 signature by the author's RNS identity key. |

### Commit (governance schema)

A signed Git-DAG record in `/norms` or `/wot`, synced via `rngit` (target).

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `author` | `ReticulumIdentityHash` | yes | Signer of the commit. |
| `parent` | string or null | yes | Parent commit hash. |
| `timestamp` | integer | yes | Time of the commit. |
| `signature` | string | yes | Hex-encoded Ed25519 signature. |
