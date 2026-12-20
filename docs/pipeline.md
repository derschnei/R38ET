# R38ET · Entscheidungsweg

Mermaid-Quelle für `CONCEPT.md`. GitHub rendert den Block direkt.

```mermaid
flowchart TD
    H["L0 · human [alice, bob, charlie]"]
    M["L1–7 · intermediate levels"]
    Q8{"L8 · veto"}
    S["stable — survived 8 rounds"]
    K["Committees — attest, no address, no signature"]

    H -->|report · handshake quorum| M
    M -->|pass| Q8
    Q8 -->|pass| S

    K -.->|attest| M

    %% Norm hierarchy connectors: lex superior (downward) and subsidiarity (upward)
    H -->|lex superior| M
    M -->|subsidiarity| H
    M -->|lex superior| Q8
    Q8 -->|subsidiarity| M

    linkStyle 5,7 stroke:#4a7fb5,stroke-width:2
    linkStyle 6,8 stroke:#C8641E,stroke-width:2

    classDef human fill:#16202e,stroke:#4a7fb5,stroke-width:1.5px,color:#e6e9ef
    classDef gate fill:#1b1f2a,stroke:#7a86a0,stroke-width:1.5px,color:#e6e9ef
    classDef stable fill:#1d2b22,stroke:#4f9a6a,stroke-width:1.5px,color:#e6e9ef
    classDef committees fill:#1a1a22,stroke:#8a86a0,stroke-width:1.5px,stroke-dasharray:4 3,color:#e6e9ef

    class H human
    class M,Q8 gate
    class S stable
    class K committees
```
