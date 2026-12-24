# Integrations — What R38ET Builds On

R38ET does not replace the tools it uses. This page states, for each existing technology, what it supplies, what R38ET adds on top of it, and where the integration lives in code and schema. Terms are defined in [GLOSSARY](GLOSSARY.md); what the mesh adds is described in [MECHANISMS](MECHANISMS.md).

## Reticulum (RNS) and LXMF

**What it supplies.** Reticulum is a cryptography-based mesh networking stack that runs over any physical medium — LoRa, packet radio, serial, Wi-Fi, TCP/IP. It provides cryptographic identities and their 16-byte truncated SHA-256 identity hashes, the Ed25519 keys used to sign attestations and norm commits, and the store-and-forward transport. LXMF adds messages addressed by destination hash rather than by a server. Together they let assemblies deliberate without a central operator or a functioning state.

**What R38ET adds.** The identity hash becomes the user's `identity_hash` and the address of a real person in the Web of Trust; transport carries the SAS commitments, reveals and attestations; and no directory or server is needed to find a node.

**In the code.**

| Element | Location | Role |
| :--- | :--- | :--- |
| `ReticulumIdentityResolver.get_local_identity_hash` | `src/sp0t_node.py` | Resolves the local 32-hex identity hash from the running `rnsd`; refuses to start (fail-closed) if `rns` is missing or `rnsd` is unreachable. |
| `sp0t_node.py start` / `status` | CLI | Start the runtime daemon, print the local Reticulum identity and attestation count. |
| `ReticulumIdentityHash` | both schemas | Field type for all identity references (`identity_hash`, `subject_hash`, `attestor_hash`, `author_hash`, `delegate_hash`). |
| `rns` | dependency (`pyproject.toml`, README) | The only mandatory runtime dependency besides `jsonschema`. |

Identities are never hardcoded or bundled into Git or the filesystem; they are resolved dynamically from `rnsd` following the Zen of Reticulum. Key material and the 24-word BIP-39 seed phrase remain local wallet details.

## rngit and the Git DAG

**What it supplies.** Git as a content-addressed commit graph: each commit carries author, parent and timestamp, so any rewrite of history is detectable. `rngit` is the Git-based synchronisation tool for distributing the ledger repositories.

**What R38ET adds.** Two ledgers stored as signed Git DAGs: `/norms` (levels L1–L8) as the single source of truth for norms, and `/wot` for attestations and mandates. Norm amendments and WoT attestations are signed with the author's Reticulum Ed25519 key. The trust model is attribution and inspectability — who signed what, when, on top of which parent — not blockchain-style trustlessness.

**Ledger layout.** Paths used by the schemas and runtime:

| Path | Content |
| :--- | :--- |
| `/boards/<level>/BoardL<level>.json` | Complete `Board` record per commit; Git history carries the DAG. |
| `/wot/attestation_chain.jsonl` | `WoTAttestation` records. |
| `/wot/mandates.jsonl` | `Mandate` records binding users to boards and committees; a recall is a newer state without the mandate. |
| `/norms/<level>/Norm§<level>.<...>.json` | `NormAxiom` and `NormDerivation` records. |
| `wot/attestations.json` | Local transition store today, written by `WoTManager`. |

**In the code and schema.** The runtime does not call `rngit` directly: `WoTManager` persists to `wot/attestations.json` (`load_state` / `save_state`) as the transition store, and syncing to the `/wot` and `/norms` Git ledgers via `rngit` is the target design. The schema models a signed ledger record as `Commit` (`author`, `parent`, `timestamp`, `signature`) and a norm amendment as `NormRecord` (including `norm_hash` and `parent_hash`).

## Catala

**What it supplies.** Catala is a legal DSL that transliterates statutory prose into executable form, keeping the text and its formal reading in one artifact. `catala check` type-checks and evaluates a scope's definitions.

**What R38ET adds.** Norm `text` in the Norm Ledger is Markdown that embeds a `catala` block. Before a norm enters the ledger, `catala check` is run so that scope conflicts and unknown consequences become visible. The tool makes conflicts visible; people still decide.

**In the code.**

| Element | Location | Role |
| :--- | :--- | :--- |
| `run_catala_check(filepath)` | `src/sp0t_node.py` | Runs `catala check` with a 30 s timeout. Missing file, non-zero exit or timeout → false. Missing `catala` binary → skipped and reported as success (**fail-open**, current caveat). |
| `sp0t_node.py check-norm <file>` | CLI | Exit code 0 on pass, 1 on fail. |
| `norms/level_1/human_rights.catala` | repository | Example specification: the L8 fundamental invariants template (`Person`, `HumanRightsInvariant`). |
| `NormAxiom.text`, `NormDerivation.text` | schema | Norm text as Markdown including the embedded Catala block. |

The planned **NormLinter** — a separate, assistive, fail-closed deontological checker — is described in [MECHANISMS](MECHANISMS.md#distributed-ledger); it is not implemented yet.

## Schema validation (jsonschema)

[`schemas/r38et.schema.json`](../schemas/r38et.schema.json) is the single JSON Schema draft 2020-12 document for the data model. It defines the primitive types (`Level`, `BoardIndex`, `BoardTile`, `GhaTile`, `Timestamp`, `ReticulumIdentityHash`, `SASHash`, `Domain`, `Role`, `UserStatus`) and composite types (`Board`, `Committee`, `Mandate`, `WoTAttestation`, `NormAxiom`, `NormDerivation`, `User`, `UserRecord`, `NormRecord`, `Commit`); coordinates are plain `{ lat, lon }` objects on `Board.exact_coords`. `jsonschema` is a declared runtime dependency for validating records against it. Every type and field is listed in the [GLOSSARY](GLOSSARY.md#data-model).
