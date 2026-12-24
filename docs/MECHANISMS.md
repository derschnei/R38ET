# Mechanisms — What the R38ET Mesh Adds

The existing technologies — Reticulum, LXMF, Git and Catala — provide transport, signed history and formal checking (see [INTEGRATIONS](INTEGRATIONS.md)). They do not, on their own, establish who is a person, prevent a person from being counted twice, or keep formal flags visible when a council overrides them. The mesh layer adds three mechanisms for that. Their terms are defined in [GLOSSARY](GLOSSARY.md); the runtime is `src/sp0t_node.py`.

## SAS commit-reveal handshake

**What it is.** A face-to-face protocol that binds proof of physical presence to a cryptographic commitment opened only later. The code implements it in `SASHandshake`.

**Why it is needed.** Creating an identity or ratifying a decision should cost a real physical act. Forging a thousand identities then costs a thousand sequential acts where they can be seen. The handshake also replaces the classical CAPTCHA as proof of presence: instead of gating access behind perceptual tests that machines increasingly solve and that exclude people with certain disabilities, presence is proven in person and grounded in the mesh and the Web of Trust.

**How it runs.**

```mermaid
sequenceDiagram
    autonumber
    participant A as Human A
    participant B as Human B

    A->>B: SAS commitment · SHA256(nonce_a : pubkey_a)
    B->>A: SAS commitment · SHA256(nonce_b : pubkey_b)
    A->>B: reveal nonce_a
    B->>A: reveal nonce_b
    A->>A: verify commitment · compute 6-digit code
    B->>B: verify commitment · compute 6-digit code
    A->>B: compare SAS code in person
    B->>A: confirm 6-digit code matches
    Note over A,B: both derive the same sas_hash = sha256(sas_code : sas_salt)
```

1. **Commit.** Each participant generates a secret nonce and sends `SHA256(nonce : pubkey)` over the mesh (`make_nonce_commitment`).
2. **Reveal.** Each reveals the nonce; the other verifies it against the prior commitment in constant time with `hmac.compare_digest` (`verify_nonce_commitment`).
3. **Mutual derivation and comparison.** Both derive the same 6-digit code from both public keys and both nonces, sorted symmetrically (`derive_mutual_sas`), and compare it in person. For a stand-alone code, `generate_code` produces a random 6-digit value.
4. **Commitment for storage.** The verified code is salted and hashed: `commit_sas` returns `commitment = SHA256(sas_code : sas_salt)` and the salt; `verify_sas` checks a code and salt against a stored commitment in constant time. The stored value is the `SASHash` (`sas_hash`) that a `WoTAttestation` carries as proof of the handshake, without exposing the short code itself.

**Where it is used.** At two points in the lifecycle:

- **Admitting changes to the Web of Trust** — adding or removing members, or moving to another board. An existing member attests in person that the subject is a real human (recorded through `WoTManager.add_attestation`).
- **Ratifying council decisions** — the co-chairs confirm and co-sign an adopted motion using the same handshake.

**In the code and CLI.**

| Element | Location | Role |
| :--- | :--- | :--- |
| `SASHandshake.generate_code` | `src/sp0t_node.py` | Random 6-digit code for stand-alone use. |
| `SASHandshake.make_nonce_commitment` / `verify_nonce_commitment` | `src/sp0t_node.py` | Phase 1–2 commitment and constant-time check. |
| `SASHandshake.commit_sas` / `verify_sas` | `src/sp0t_node.py` | Salted `sas_hash` commitment and check. |
| `SASHandshake.derive_mutual_sas` | `src/sp0t_node.py` | Symmetric 6-digit code from both keys and nonces. |
| `sp0t_node.py sas` | CLI | Stand-alone code, phase-1 commitment, or mutual code from keys/nonces. |

**Current limits.** The runtime requires a non-empty `signature` on an attestation and stores it; cryptographic verification of the Ed25519 signature against the attestor's key is not yet performed by `add_attestation`.

## Web of Trust

**What it is.** The admission and delegation structure built on the first principle, one person, one voice. The first principle turns identity into the load-bearing element of the whole structure: a single forged neighbourhood node is a forged delegate on every level above it.

**What it must guarantee.** Two things:

- **Reject sybils** — entities that claim to be persons in order to be counted twice.
- **Make the delegation chain verifiable end to end** — any participant can trace a delegate at L8 back through the councils that mandated them to the persons who mandated them. A chain verified only at its ends is not verified.

**How admission works (Progressive Admission).** A subject is admitted once at least one existing member attests in person, via the SAS handshake, that the subject is a real human. `WoTManager.add_attestation` enforces the rules:

- no self-attestation (`attestor_hash == subject_hash` is rejected);
- a valid `BoardIndex` and `BoardTile` for the meeting;
- a non-empty mandatory RNS signature;
- duplicate attestations by the same attestor for the same subject return `duplicate` and do not add a second record;
- the salted `sas_hash` is computed from the verified code and salt.

`is_admitted(subject_hash)` is true as soon as any attestation exists for the subject; `get_attestation_count` returns how many attestors vouch for them.

**Where the state lives.** The target ledger is `/wot` as a signed Git DAG — `wot/attestation_chain.jsonl` for attestations and `wot/mandates.jsonl` for mandates. Today `WoTManager` persists to the local transition store `wot/attestations.json` (`load_state` / `save_state`). Mandates, recall and the `Board`/`Committee` relationships they bind are described in the [GLOSSARY](GLOSSARY.md#data-model-fields) and defined in [`schemas/r38et.schema.json`](../schemas/r38et.schema.json).

**Human lifecycle.** `HumanLifecycleManager` handles transitions that must remain attributable in the Git history rather than hidden in nested lists:

- `relocate_human(record, new_board_index)` — moving to another board (a commit in history, validated `BoardIndex`).
- `mark_deceased(record, timestamp)` — sets status `INACTIVE` and releases the `GhaTile` back to the planetary commons.
- `resolve_gha_collisions(records)` — deterministic *Lex Prior* resolution when disconnected mesh partitions merge: the earliest `created_at` keeps the tile (tie-broken by `identity_hash`), later claimants are re-indexed to the next free decrementing tile; exhausting the 33-bit space raises an error.

**In the code.**

| Element | Location | Role |
| :--- | :--- | :--- |
| `WoTManager` | `src/sp0t_node.py` | Attestation store (`wot/attestations.json`), admission rules, counts. |
| `HumanLifecycleManager` | `src/sp0t_node.py` | Relocation, death, `GhaTile` collision resolution. |
| `SpatialTileValidator` | `src/sp0t_node.py` | Validates `BoardIndex`, `BoardTile` (and level-specific resolution), `GhaTile`. |
| `sp0t_node.py attest` | CLI | Adds an attestation from attestor, subject, SAS code/salt, board and signature. |

## Norm Ledger

**What it is.** The `/norms` Git DAG (levels L1–L8), in which norms are stored as signed commits and amended by newer commits. History is the amendment mechanism; Git provides attribution and makes rewrites detectable, without blockchain trustlessness. Norms are either **axioms** (`NormAxiom`, stated directly) or **derivations** (`NormDerivation`, with `derives_from` references to existing norms).

**Hierarchy.** L8 carries the thinnest, most binding norms (basic human rights); L1 the densest, most local ones (local agreements). Higher levels decide fewer things. A norm's `level` field records its validity level; the `NormRecord` in the governance schema additionally carries `norm_hash`, `author_hash`, `timestamp`, optional `parent_hash` and the author's Ed25519 `signature`.

**How a norm enters.** Candidate norms are checked with `catala check` before merge (`run_catala_check`, CLI `check-norm`). The norm `text` is Markdown with an embedded `catala` block, as in the example specification shipped at `norms/level_1/human_rights.catala`. The check makes scope conflicts and unknown consequences visible; it never decides.

**Behaviour of `run_catala_check`.**

- file missing → returns false (rejected);
- `catala` returns non-zero or times out (30 s) → returns false;
- `catala` binary not installed → the check is skipped and reported as success (**fail-open** today);
- success → returns true.

**NormLinter (planned).** A separate deontological checker, strictly assistive. It flags a violation and fails closed — in doubt it reports the doubt rather than passing the norm — but it never decides. If a council overrides a flagged violation, the override is recorded with the flag still attached and visible to everyone downstream. An automatic block would be a decision made by a system nobody elected and nobody can recall.

**In the code.**

| Element | Location | Role |
| :--- | :--- | :--- |
| `run_catala_check(filepath)` | `src/sp0t_node.py` | Runs `catala check`; fail-closed except missing binary. |
| `sp0t_node.py check-norm <file>` | CLI | Exit code 0 on pass, 1 on fail. |
| `NormAxiom`, `NormDerivation`, `NormRecord`, `Commit` | `schemas/` | Schema definitions for norm payloads and signed commits. |
| `norms/level_1/human_rights.catala` | repository | Example Catala specification (L8 invariant template). |
