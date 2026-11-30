# R38ET_mesh: Think Global, Act Local
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/Code-python%203.10+-blue.svg)](https://www.python.org/downloads/)
[![Network: Reticulum](https://img.shields.io/badge/Mesh-Reticulum-blue.svg)](https://github.com/markqvist/Reticulum)
[![DSL: Catala](https://img.shields.io/badge/DSL-Catala-orange.svg)](https://catala-lang.org/)
![Development](https://img.shields.io/badge/version-pre--alpha-red.svg)

## Power is given — let's stop giving it away

> We are taking it back. Not by petitioning the masters, but by building the new world within, over, under and around the shell of the old. [Zen of Reticulum: Fabric Of The Independent](https://github.com/markqvist/Reticulum/blob/master/Zen%20of%20Reticulum.md#viii-fabric-of-the-independent)

The prevailing order is locked into growth as compulsion, pseudo-democracy, and technocratic control — treating people and ecosystems as inventory while wealth buys influence.

The **R38ET movement** (*"reset '38"*) proposes not a seizure of power, but a grassroots build-up of self-sovereign communities: replacing the competitive **"Let's go!"** of accumulation with **"Let go."** of centralized property and coercive bureaucracies. 

Read the full critique and vision in [MANIFESTO](docs/MANIFESTO.md).
"Old social" media: [![Reddit](https://img.shields.io/badge/Reddit-r%2FR38ET-FF4500?logo=reddit&logoColor=white)](https://reddit.com/r/R38ET)
[![YouTube](https://img.shields.io/badge/YouTube-R38ET-FF0000?logo=youtube&logoColor=white)](https://youtube.com/@R38ET)

## Philosophical Lineage

R38ET draws on ethical, commons, council-theory, and ecological traditions — from Ostrom's *Governing the Commons*, Kelsen's norm hierarchy, and Raworth's *Doughnut Economics* to Reticulum, Catala, and Git. Each source is examined for what it supplies and what the architecture refuses. See [PHILOSOPHY](docs/PHILOSOPHY.md).

## Historical Register

[HISTORY](docs/HISTORY.md) records 40 historical attempts at commons governance, councils, and self-administration — from Sumerian canal commons and Athenian sortition to the Paris Commune, Spanish collectives, Project Cybersyn, and Rojava — asking what was attempted, how it was organised, and why it ended.

## Features of the `sp0t_node` Software

See [CONCEPT](docs/CONCEPT.md) for detailed implementation of the architecture.
- **Spatial & Ecological Anchoring:** Binds boards to geographic coordinates for map discovery and users to a local board, cryptographic identity keys, and a biocapacity tile.
- **Mesh Infrastructure & Transport:** Runs serverless over [Reticulum (RNS)](https://github.com/markqvist/Reticulum) and [LXMF](https://github.com/markqvist/LXMF) across any physical medium (LoRa, packet radio, serial, Wi-Fi, TCP/IP).
- **Human-Only Web of Trust (WoT):** Uses a physical proximity, face-to-face SAS commit-reveal handshake for progressive admission and bot/Sybil protection.
- **Norm Library & WoT Graph:** Replaces heavy relational databases with a distributed Git repository (`/norms`, `/wot`) as the single source of truth — storing all norm amendments and WoT attestations as signed commits, synced via `rngit`.
- **Norm Linter:** Evaluates candidate norms with [Catala](https://catala-lang.org/) (`catala check`) before `git merge` and flags conflicts with higher-level norms.
- **Public Discourse (RRC):** Connects each neighbourhood board to a zero-directory `Reticulum Relay Chat` channel for agendas, meetings, and handshake coordination.

## Quickstart

### 1. Dependencies

- **Core Runtime (Python 3.10+):**
  Install [Python](https://www.python.org/downloads/) and mesh dependencies:
  ```bash
  pip install rns jsonschema
  ```

- **Optional: Legal DSL Compiler ([Catala](https://catala-lang.org/)):**
  Required only for formal norm verification (`catala check`) via [OCaml/opam](https://ocaml.org/install):
  ```bash
  opam install catala
  # Optional IDE / editor language server:
  # opam install catala-lsp
  ```

### 2. Download `sp0t_node`
**pre-alpha, no release yet!**
github.com/R38ET/release/releases/latest

### 3. Start the Daemons `rns` and `sp0t_node`
```bash
rnsd
python3 src/sp0t_node.py start
```

### 4. Joining the R38ET_mesh

There are two ways in, and neither of them runs through this repository.

**Through people.** The mesh grows by physical presence. Find someone who is already a member, meet them, and complete a SAS handshake. That is the whole admission process — no application, no account, no server.

**Through the map.** Boards publish their location to an OpenStreetMap layer when they are founded, so that people who hear about R38ET online can see whether there is a board near them. The layer is fed from the boards' own repo data, not from a centrally maintained list. Location precision follows the board's level:

- **Level 1 (neighbourhood):** coordinates rounded to 0.01° — a point roughly 1 km across, not an address.
- **Level 2 and above (public institutions):** exact coordinates. These bodies are public by nature and already have a published address.

A marker is a claim made by the board at founding, not a verified fact. Treat it as a hint about where to look, not as proof that a board exists.

#### Telemetry
The OSM-layer does not collect anything of its own. It reads what Reticulum already carries — announces, path discovery, link metrics — and renders it.

Anything a node publishes beyond that follows three rules:

1. **Opt-in.** Off by default. A node that has not enabled it sends nothing.
2. **Declared.** Every telemetry destination is named in the node's `config/`, so it can be read, audited and disabled without reading source code.
3. **Local first.** The node can always inspect its own telemetry stream before anyone else sees it.

No telemetry is a condition of membership. A node that publishes nothing is a full member.

## License
Documentation (`.md`) is licensed under **CC BY-SA 4.0** and code (`.py`, `.json`) under **GPL-3.0+**.  
See [LICENSE](LICENSE) for details.
