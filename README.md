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

[HISTORY](docs/HISTORY.md) records attempts at commons governance, councils, and self-administration — from Sumerian canal commons and Athenian sortition to the Paris Commune, Spanish collectives, Project Cybersyn, and Rojava — asking what was attempted, how it was organised, and why it ended.

## Features of the `sp0t_node` Software

See [CONCEPT](docs/CONCEPT.md) for detailed implementation of the architecture.
- **Spatial & Ecological Anchoring:** Binds boards to geographic coordinates for map discovery and users to a local board, cryptographic identity keys, and a biocapacity tile.
- **Mesh Infrastructure & Transport:** Runs serverless over [Reticulum (RNS)](https://github.com/markqvist/Reticulum) and [LXMF](https://github.com/markqvist/LXMF) across any physical medium (LoRa, packet radio, serial, Wi-Fi, TCP/IP).
- **Human-Only Web of Trust (WoT):** Uses a physical proximity, face-to-face SAS commit-reveal handshake for progressive admission and bot/Sybil protection.
- **Norm Library & WoT Graph:** Replaces heavy relational databases with a distributed Git repository (`/norms`, `/wot`) as the single source of truth — storing all norm amendments and WoT attestations as signed commits, synced via `rngit`.
- **Norm Linter:** Evaluates candidate norms with [Catala](https://catala-lang.org/) (`catala check`) before `git merge` and flags conflicts with higher-level norms.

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

There is exactly one way in: an existing member admits you. No application, no account, no server, and nothing in this repository grants access. Admission is a person completing a SAS handshake with you — that is the whole process.

**Finding a council.** The OSM layer publishes the coordinates of every board, so you can see whether a council already sits nearby. Coordinates are a board's geographic anchor, not a place you have to travel to: to make contact, fill in the council's contact form over LXMF or write to individual members directly.

1. **Check the map.** Open the OSM layer and look for a council on your own board tile or within reachable distance. If nothing is marked, no council has been founded in that area yet — and without a member, there is no way in from here.
2. **Contact the nearest council.** Send a message over LXMF — through the council's contact form or to individual members — and arrange the meeting at which the handshake happens.

Location precision follows the board's level: Level 1 (neighbourhood) coordinates are rounded to 0.01°, a point roughly 1 km across, not an address. Level 2 and above (public institutions) publish exact coordinates, as those bodies are public by nature and already have a published address.

## License
Documentation (`.md`) is licensed under **CC BY-SA 4.0** and code (`.py`, `.json`) under **GPL-3.0+**.  
See [LICENSE](LICENSE) for details.
