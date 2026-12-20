# R38ET · Entscheidungsweg

Mermaid-Quelle für `CONCEPT.md`. GitHub rendert den Block direkt.

```mermaid
flowchart TD
    H["L0 · human — means, cannot fully say"]
    P["L1 · plenum of 18 — believes, may not check"]
    D["Decision — council commit, the only signature"]
    R["refused"]
    N["nothing exists — never decidable, not overruled"]
    S["stable — survived 8 rounds"]
    K["Committees — attest, no address, no signature"]

    H -->|report| P
    P -->|handshake quorum| D
    P -->|no quorum| R

    D -->|pass| Q2{"L2 · wording"}
    Q2 -->|pass| Q3{"L3 · local ordinances"}
    Q3 -->|pass| Q4{"L4–L6 · district, region, nation"}
    Q4 -->|pass| Q7{"L7 · syntax consensus 2/3"}
    Q7 -->|pass| Q8{"L8 · veto"}
    Q8 -->|pass| S

    Q2 -->|fail| R
    Q3 -->|fail| R
    Q4 -->|fail| R
    Q7 -->|fail| R
    Q8 -->|fail| R

    R --> N
    K -.->|attest| Q2

    %% Norm hierarchy connectors: lex superior (downward) and subsidiarity (upward)
    H -->|lex superior| P
    P -->|subsidiarity| H
    P -->|lex superior| Q2
    Q2 -->|subsidiarity| P
    Q2 -->|lex superior| Q3
    Q3 -->|subsidiarity| Q2
    Q3 -->|lex superior| Q4
    Q4 -->|subsidiarity| Q3
    Q4 -->|lex superior| Q7
    Q7 -->|subsidiarity| Q4
    Q7 -->|lex superior| Q8
    Q8 -->|subsidiarity| Q7

    linkStyle 16,18,20,22,24,26 stroke:#4a7fb5,stroke-width:2
    linkStyle 17,19,21,23,25,27 stroke:#C8641E,stroke-width:2

    classDef human fill:#16202e,stroke:#4a7fb5,stroke-width:1.5px,color:#e6e9ef
    classDef plenum fill:#1a2433,stroke:#5b8fc7,stroke-width:1.5px,color:#e6e9ef
    classDef decision fill:#1d2b22,stroke:#4f9a6a,stroke-width:1.5px,color:#e6e9ef
    classDef gate fill:#1b1f2a,stroke:#7a86a0,stroke-width:1.5px,color:#e6e9ef
    classDef stable fill:#1d2b22,stroke:#4f9a6a,stroke-width:1.5px,color:#e6e9ef
    classDef refused fill:#2b1d1d,stroke:#a05a5a,stroke-width:1.5px,color:#e6e9ef
    classDef nothing fill:#241d1d,stroke:#8a5a5a,stroke-width:1.5px,stroke-dasharray:4 3,color:#e6e9ef
    classDef committees fill:#1a1a22,stroke:#8a86a0,stroke-width:1.5px,stroke-dasharray:4 3,color:#e6e9ef

    class H human
    class P plenum
    class D decision
    class Q2,Q3,Q4,Q7,Q8 gate
    class S stable
    class R refused
    class N nothing
    class K committees
```
