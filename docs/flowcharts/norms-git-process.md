# R38ET · Git Norm Amendment Process

Mermaid schema of the R38ET Git process for norm amendments and attestations. Git is the
content-addressed DAG ledger (`/norms`, `/wot`): every norm, delegation and revocation is a
signed commit, and sync happens via `rngit` over the mesh.

```mermaid
flowchart TD
    subgraph H["1 · Human"]
        A["Human author<br/>draft norm / amendment"]
    end

    subgraph V["Optional validation (assistive only)"]
        D{"catala check<br/>formal reading parses?"}
        E{"NormLinter<br/>deontological check vs. higher norms"}
        F["Conflict flag"]
    end

    subgraph P["2 · Proposal (working branch)"]
        B["Proposal branch<br/>local Git repository"]
        C["Signed draft commits<br/>author · parent · timestamp · Reticulum Ed25519 key"]
    end

    subgraph DEL["3 · Deliberation and decision (humans only)"]
        G["Council deliberation<br/>affected levels · cadence"]
        Q{"Quorum reached?<br/>51% reversible · 2/3 half-reversible · 100% final"}
        S["SAS commit-reveal handshake<br/>co-chairs confirm and co-sign"]
    end

    subgraph M["4 · Merge into ledger (/norms)"]
        I["Signed decision commit<br/>Reticulum Ed25519"]
        J["Merge commit<br/>into the norm DAG"]
        K["Canonical HEAD<br/>content-addressed · attributable · inspectable"]
    end

    subgraph Y["5 · Sync and audit"]
        R["rngit sync<br/>Reticulum / LXMF mesh"]
        N["Replica verification<br/>signatures · parent hashes · history"]
    end

    subgraph ND["Norm data type · level L1–L8"]
        NR["Norm record<br/>level · text · scope · author · signature"]
        N8["L8 · Basic Human Rights<br/>thinnest norm · Council Codex"]
        N7["L7 · Continental Accords"]
        N6["L6 · Federal Law"]
        N5["L5 · State Acts"]
        N4["L4 · Regional Statutes"]
        N3["L3 · City Codes"]
        N2["L2 · District Directives"]
        N1["L1 · Local Agreements<br/>densest norm · Plenum Council"]
    end

    %% Human -> optional validation -> proposal branch
    A -->|"start proposal"| B
    A -.->|"option: validate first"| D
    D -->|"no · return to author"| A
    D -->|"yes"| E
    E -->|"flag"| F
    E -->|"clean"| B
    F -->|"recall to author"| A
    B --> C

    %% Deliberation, merge, sync
    C --> G
    G --> Q
    Q -->|"no"| B
    Q -->|"yes"| S
    S --> I
    I --> J
    J --> K
    K --> R
    R --> N
    N -->|"converged"| K

    %% Committees attest without address or signature
    K -.-|"committee attest"| AT["Committees<br/>attest · no address · no signature"]

    %% Later lifecycle events are ordinary signed commits
    K -.->|"delegation / revocation / recall"| L["Subsequent commits<br/>recall runs downward"]

    %% Every norm carries its level (L1-L8 norm hierarchy)
    K -->|"norm records grouped by level"| NR
    NR --> N8
    N8 -->|"lex superior ↓ · lower norms satisfy higher invariants"| N7
    N7 --> N6
    N6 --> N5
    N5 --> N4
    N4 --> N3
    N3 --> N2
    N2 -->|"subsidiarity ↑ · unclaimed matters fall downward"| N1

    %% Optional validation / recall edges
    linkStyle 1,2,4,6 stroke:#C8641E,stroke-width:2px,color:#C8641E

    %% Main flow
    linkStyle 0,3,5,7,8,9,10,11,12,13,14,15,16,17 stroke:#2B6CB0,stroke-width:2px,color:#1D4ED8

    %% Committees and lifecycle
    linkStyle 18,19 stroke:#7C3AED,stroke-width:1.8px,color:#7C3AED

    %% Norm data type and level hierarchy L1-L8
    linkStyle 20,21,22,23,24,25,26,27,28 stroke:#0F6A38,stroke-width:2px,color:#0F6A38

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.6px,color:#3B1A6E
    classDef wot fill:#E8F4F0,stroke:#0F766E,stroke-width:1.8px,color:#133A26
    classDef norms fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class A human
    class G,Q board
    class AT committee
    class S,N wot
    class B,C,D,E,F,I,J,K,R,L,NR,N8,N7,N6,N5,N4,N3,N2,N1 norms
```

**Roles**

- **Human author:** starts from a plain-text draft and may *optionally* run validation before creating the proposal branch.
- **Optional validation:** `catala check` and the NormLinter are assisting checks only; in doubt the linter reports the doubt and fails closed, but never decides. A **conflict flag** is a recall to the author (revise and resubmit); validation is never mandatory.
- **Proposal branch:** plain-text drafts become signed commits with author, parent, timestamp and Reticulum Ed25519 signature.
- **Deliberation:** the only deciders are people in council; quorum follows reversibility, and co-chairs ratify via the SAS commit-reveal handshake.
- **Ledger:** the ratified norm enters `/norms` as signed commits and a merge commit; the canonical HEAD is content-addressed and attributable. Each norm is a typed record carrying its `level` (L1–L8): L8 Basic Human Rights is the thinnest, most binding norm, L1 Local Agreements the densest. The hierarchy applies *lex superior* downward (lower norms must satisfy higher invariants) and subsidiarity upward (unclaimed matters fall to the lowest competent level).
- **Sync and audit:** `rngit` replicates the DAG over Reticulum/LXMF; replicas verify signatures and parent hashes independently.
- **Lifecycle:** delegations, revocations and recalls are subsequent signed commits; recall runs downward and committees attest without address or signature.
