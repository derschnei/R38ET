# Example Process · Public Transport in the R38ET Council System

Mermaid flowchart of the concrete case of fare-free public transport across the vertical
council levels L0–L4. The five phases correspond to the accompanying infographics:

1. **Phase 1 · Proposal Transport:** A grassroots initiative originates at the base (L1) and ascends stepwise through L2 and L3 to the regional congress (L4).
2. **Phase 2 · Option Formulation:** The Level-4 Council and the Infrastructure & Transportation Committee jointly elaborate concrete voting options (deliberative coupling).
3. **Phase 3 · Option Feedback:** The elaborated options flow directly back to the base (L1).
4. **Phase 4 · Base Voting:** The base votes; the result is transmitted directly to the committee and reported to the regional council.
5. **Phase 5 · Decision Implementation:** The committee implements the decision (timetable, operations, network) and reports the outcome.

L0 · Human is the foundation: humans are members (“is member of”) of the base at Level 1.

```mermaid
flowchart TD
    subgraph L0["Level 0 · Human"]
        HUMAN["L0 · Human<br/>people · foundation, no council"]
    end

    subgraph L1["Level 1 · Base (citizens)"]
        INIT["Grassroots initiative<br/>proposal from the neighbourhood"]
        VOTE["Base vote<br/>all citizens"]
    end

    subgraph L2["Level 2 · Level-2 Council"]
        C2["Level-2 Council"]
    end

    subgraph L3["Level 3 · Level-3 Council"]
        C3["Level-3 Council"]
    end

    subgraph L4["Level 4 · Regional Congress & Committee"]
        RC["Level-4 Council<br/>Regional Congress"]
        COMM["Infrastructure & Transportation Committee<br/>transport policy domain"]
        IMPL["Technical implementation<br/>timetable · operations · network"]
    end

    INIT -->|"Phase 1 · Proposal ascends stepwise"| C2
    C2 -->|"Phase 1 · Proposal transport"| C3
    C3 -->|"Phase 1 · Proposal transport"| RC

    RC <-->|"Phase 2 · Coupling:<br/>council and committee formulate options"| COMM

    COMM -->|"Phase 3 · Option feedback<br/>directly to the base"| VOTE

    VOTE -->|"Phase 4 · Voting result<br/>directly to the committee"| COMM
    VOTE -.->|"Phase 4 · Result report"| RC

    COMM -->|"Phase 5 · Binding decision"| IMPL
    IMPL -.->|"Completion report / outcome report"| RC

    HUMAN -->|"is member of"| L1

    %% Phases coloured: line + edge label
    linkStyle 0,1,2 stroke:#2B6CB0,stroke-width:2.2px,color:#2B6CB0
    linkStyle 3 stroke:#7C3AED,stroke-width:2.2px,color:#7C3AED
    linkStyle 4 stroke:#0F766E,stroke-width:2.2px,color:#0F766E
    linkStyle 5,6 stroke:#C8641E,stroke-width:2.2px,color:#C8641E
    linkStyle 7,8 stroke:#9F1239,stroke-width:2.2px,color:#9F1239

    classDef Human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    class HUMAN Human
```
