# R38ET · Git Norm Amendment Process

Mermaid schema of the R38ET Git process for norm amendments and attestations. Git is the
content-addressed DAG ledger (`/norms`, `/wot`): every norm, delegation and revocation is a
signed commit, and sync happens via `rngit` over the mesh.

```mermaid
flowchart TD
    subgraph P["1 · Proposal (working branch)"]
        A["Human author<br/>draft norm / amendment"] --> B["Proposal branch<br/>local Git repository"]
        B --> C["Signed draft commits<br/>author · parent · timestamp · Reticulum Ed25519 key"]
    end

    subgraph V["2 · Validation (assistive only)"]
        D{"catala check<br/>formal reading parses?"}
        E{"NormLinter<br/>deontological check vs. higher norms"}
        F["Conflict flag<br/>attached and visible downstream"]
    end

    subgraph DEL["3 · Deliberation and decision (humans only)"]
        G["Council deliberation<br/>affected levels · cadence"]
        H{"Quorum reached?<br/>51% reversible · 2/3 half-reversible · 100% final"}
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

    C --> D
    D -->|no| B
    D -->|yes| E
    E -->|flag| F
    E -->|clean| G
    F --> G
    G --> H
    H -->|no| B
    H -->|yes| S
    S --> I
    I --> J
    J --> K
    K --> R
    R --> N
    N -->|converged| K

    %% Council override: decision stays human, flag remains attached
    G -.->|"override recorded<br/>flag stays attached"| F

    %% Committees attest without address or signature
    K -.-|"committee attest"| AT["Committees<br/>attest · no address · no signature"]

    %% Later lifecycle events are ordinary signed commits
    K -.->|"delegation / revocation / recall"| L["Subsequent commits<br/>recall runs downward"]

    linkStyle 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14 stroke:#2B6CB0,stroke-width:2px,color:#1D4ED8
    linkStyle 15 stroke:#C8641E,stroke-width:2px,color:#C8641E
    linkStyle 16,17 stroke:#7C3AED,stroke-width:1.8px,color:#7C3AED

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef board fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.6px,color:#3B1A6E
    classDef wot fill:#E8F4F0,stroke:#0F766E,stroke-width:1.8px,color:#133A26
    classDef norms fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26

    class A human
    class G,H board
    class AT committee
    class S,N wot
    class B,C,D,E,F,I,J,K,R,L norms
```

**Roles**

- **Proposal branch:** plain-text drafts become signed commits with author, parent, timestamp and Reticulum Ed25519 signature.
- **Catala / NormLinter:** assisting checks only; in doubt, the linter reports the doubt and fails closed, but never decides. A flagged violation may still be adopted by a council; the flag remains attached and visible downstream.
- **Deliberation:** the only deciders are people in council; quorum follows reversibility, and co-chairs ratify via the SAS commit-reveal handshake.
- **Ledger:** the ratified norm enters `/norms` as signed commits and a merge commit; the canonical HEAD is content-addressed and attributable.
- **Sync and audit:** `rngit` replicates the DAG over Reticulum/LXMF; replicas verify signatures and parent hashes independently.
- **Lifecycle:** delegations, revocations and recalls are subsequent signed commits; recall runs downward and committees attest without address or signature.
