# R38ET_mesh: Think Global, Act Local
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![Python: 3.10+](https://img.shields.io/badge/Code-python%203.10+-blue.svg)](https://www.python.org/downloads/)
[![Network: Reticulum](https://img.shields.io/badge/Mesh-Reticulum-blue.svg)](https://github.com/markqvist/Reticulum)
[![DSL: Catala](https://img.shields.io/badge/DSL-Catala-orange.svg)](https://catala-lang.org/)
![Development](https://img.shields.io/badge/version-pre--alpha-red.svg)

### Power is given — let's stop giving it away

> We are taking it back. Not by petitioning the masters, but by building the new world within, over, under and around the shell of the old. [Zen of Reticulum: Fabric Of The Independent](https://github.com/markqvist/Reticulum/blob/master/Zen%20of%20Reticulum.md#viii-fabric-of-the-independent)

[![Reddit](https://img.shields.io/badge/Reddit-r%2FR38ET-FF4500?logo=reddit&logoColor=white)](https://reddit.com/r/R38ET)
[![YouTube](https://img.shields.io/badge/YouTube-R38ET-FF0000?logo=youtube&logoColor=white)](https://youtube.com/@R38ET)
 (move to Feediverse)

#### [MANIFESTO](docs/MANIFESTO.md) shows the movement's central conclusions: the critique (problems), the principles it rests on, and the proposals.
  - The prevailing order is locked into growth as compulsion, pseudo-democracy, and technocratic control — treating people and ecosystems as inventory while wealth buys influence.
  - The **R38ET movement** (*"reset '38"*) proposes not a seizure of power, but a grassroots build-up of polycentric self-sovereign communities, replacing the competitive accumulation of centralized property and coercive bureaucracies.

#### [PHILOSOPHY](docs/PHILOSOPHY.md) is the intellectual line: where the building blocks come from and what each source actually delivers. 

#### [HISTORY](docs/HISTORY.md) is a chronological register of attempts — where something like this was tried, dated, with what happened to it. 

#### [CONCEPT](docs/CONCEPT.md) is the synthesis: how the parts fit into one architecture. 
🌐 R38ET_mesh: Web of Trust — one person, one voice: only a verified user can attest another, so sybils are rejected and every delegation chain can be traced back to the people who mandated it.

- [MECHANISMS](docs/MECHANISMS.md)
	- *Handshake 🤝 git commit to /wot* SAS commit-reveal handshake proves physical presence without exposing identity beforehand — it admits changes to the Web of Trust and replaces the CAPTCHA.
	- *Resolution 📜 git commit to /norm* Norms are amended as signed commits in a distributed Git repository and checked with a legal DSL before they enter; the tool flags, people decide. 
- [INTEGRATIONS](docs/INTEGRATIONS.md)
	- rns: 📡 *Mesh transport* (rngit, LXMF, ...)
	- git: 📚 *Ledger Layer* (/norm, /wot)
	- H3, OSM: 🗺️ *Spatial & ecological anchoring* | Every board and every user is tied to one address in a finite, mappable space — findable for neighbours, not traceable beyond what its level allows. 

See [GLOSSARY](docs/GLOSSARY.md) for every term not covered by the documentation above.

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

There is exactly one way in: an existing member admits you through a face-to-face SAS handshake — no application, account, server or repository access.

1. **Find a council.** Check the OSM layer for a council on your tile or within reachable distance; how precisely a board is located depends on its level ([GLOSSARY](docs/GLOSSARY.md#spatial-tiles-and-addresses)). If nothing is marked, no council has been founded in your area yet.
2. **Make contact.** Write to the council via its LXMF contact form or to individual members, and arrange the meeting at which the handshake happens.

## License
Documentation (`.md`) is licensed under **CC BY-SA 4.0** and code (`.py`, `.json`) under **GPL-3.0+**.  
See [LICENSE](LICENSE) for details.
