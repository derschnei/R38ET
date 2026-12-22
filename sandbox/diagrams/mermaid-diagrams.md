# Mermaid diagrams

Canonical Mermaid sources for the R38ET architecture diagrams, ordered by the path a person walks through the system: find a board, join the Web of Trust, propose or vote on a norm, then the organs and principles behind it.

## 1. Find a board

Open the OSM layer, look up the L1 `BoardTile` on or near your own tile, and make contact through NomadNet or LXMF to arrange the in-person meeting.

```mermaid
flowchart TD
    H["Human · newcomer"] --> O["Open OSM layer<br/>look up BoardTile · L1 rounded 0.01° · L2+ exact"]
    O --> F{"Board on own tile<br/>or within reachable distance?"}
    F -->|"no"| NONE["No board founded here yet<br/>no member · no entry"]
    F -->|"yes"| C["L1 contact via NomadNet<br/>council contact form · member LXMF addresses"]
    C --> L["Write to the council over LXMF<br/>arrange a face-to-face meeting"]
    L --> J["Join the WoT · SAS handshake in person"]

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    classDef lookup fill:#FFF3E2,stroke:#C8641E,stroke-width:1.8px,color:#7A3E00
    classDef board fill:#E9F5EC,stroke:#0F6A38,stroke-width:1.8px,color:#133A26
    classDef stop fill:#F3EEFB,stroke:#7C3AED,stroke-width:1.8px,color:#3B1A6E
    classDef next fill:#EAF2FB,stroke:#2B6CB0,stroke-width:1.8px,color:#133A26
    class H human
    class O,F lookup
    class C board
    class NONE stop
    class L,J next
```

## 2. Join the WoT

An existing attestor and a candidate run the SAS handshake in person; on a matching code the attestor signs the attestation and appends it to `/wot_attestations`.

```mermaid
sequenceDiagram
    autonumber
    participant A as Human A · attestor
    participant B as Human B · candidate
    participant W as /wot_attestations · ledger

    Note over A,B: in person · SAS handshake
    A->>B: SAS commitment · SHA256(nonce_a : pubkey_a)
    B->>A: SAS commitment · SHA256(nonce_b : pubkey_b)
    A->>B: reveal nonce_a
    B->>A: reveal nonce_b
    A->>A: verify commitment · compare 6-digit SAS code
    B->>B: verify commitment · compare 6-digit SAS code
    alt success · code matches
        rect rgb(227, 245, 232)
            A->>A: sign attestation · attestor, subject, timestamp, sas_hash, board_tile
            A->>W: append WoTAttestation to /wot_attestations
            W-->>B: is_admitted · membership confirmed
        end
    else failure · mismatch
        rect rgb(252, 232, 228)
            A->>B: abort · no record written
        end
    end
    Note over A,W: relocate / remove additionally require board quorum + handshakes
```

## 3. Propose / vote on a norm

The five phases along the ladder: proposal rises from L1 to the affected level, Board L(n) and Committee domain(n) deliberate options together, options cascade back down to the L1 base vote, the decision mandates board and committee, and the norm becomes effective.

```mermaid
flowchart TD
    H(("Human · L0<br/>proposer"))
    B1(("Board · L1<br/>Neighborhood Board<br/>base vote · all citizens"))
    BN(("Board · L(n)<br/>affected level"))
    C(("Committee · domain(n)<br/>drafts options · executes"))
    NORM(("Norm effective<br/>/norms[L(n)] · canonical HEAD"))

    H ==>|"propose at L1"| B1
    B1 ==>|"Phase 1 · cascade upward to affected level L(n)"| BN
    BN <==>|"Phase 2 · deliberate options with committee"| C
    C ==>|"Phase 3 · cascade downward to vote at L1"| B1
    B1 ==>|"Phase 4 · decision mandates board"| BN
    B1 ==>|"Phase 4 · decision mandates committee"| C
    BN ==>|"Phase 5 · enact norm"| NORM
    C ==>|"Phase 5 · execute · norm effective"| NORM

    linkStyle 0,1 stroke:#2B6CB0,stroke-width:2.6px,color:#2B6CB0
    linkStyle 2 stroke:#C8641E,stroke-width:2.6px,color:#C8641E
    linkStyle 3 stroke:#0F766E,stroke-width:2.6px,color:#0F766E
    linkStyle 4,5 stroke:#D97706,stroke-width:2.6px,color:#D97706
    linkStyle 6,7 stroke:#7C3AED,stroke-width:2.6px,color:#7C3AED

    classDef human fill:#FDEDE9,stroke:#C9362B,stroke-width:2.2px,color:#7A1F18
    classDef board fill:#E9F5EC,stroke:#0F6A38,stroke-width:2.2px,color:#133A26
    classDef committee fill:#F3EEFB,stroke:#7C3AED,stroke-width:2.2px,color:#3B1A6E
    classDef norm fill:#EAF2FB,stroke:#2B6CB0,stroke-width:2.2px,color:#133A26
    class H human
    class B1,BN board
    class C committee
    class NORM norm
```

## 4. Organs and seats

The paired calls between Human (L0), Board (L1), Boards (L2–L8), Committee and the two ledgers: L1 is open to all citizens, the co-chairs of L(n) sit in board L(n+1), committees attest without signature, and both ledgers sync via rngit over Reticulum / LXMF.

```mermaid
sequenceDiagram
    autonumber
    participant H as Human · L0
    participant B1 as Board · L1
    participant B2 as Boards · L2–L8
    participant C as Committee · L=n
    participant W as /wot · ledger
    participant N as /norms · ledger

    Note over H,B1: Seats — L1 Neighborhood Board open to all citizens
    Note over B1,B2: co-chairs of L(n) sit in board L(n+1) · two delegates under imperative mandate

    rect rgb(253, 237, 233)
        H->>B1: propose · vote · mandate · sit in L1
        B1-->>H: call vote · decide · report · recall
        H->>C: serve · query
        C-->>H: advise · prepare options · report
        H->>W: attest · relocate · remove (SAS)
        W-->>H: verify identity · confirm admission
        H->>N: propose · sign · ratify
        N-->>H: answer query · bind
    end

    rect rgb(234, 242, 251)
        B1->>B2: send two delegates · imperative mandate
        B2-->>B1: call vote · report · recall
        B2->>B2: cascade L2 → L8 · co-chairs sit one level up
        B1->>C: mandate · instruct · recall
        B2->>C: mandate · instruct · recall
        C-->>B1: advise · execute · report
        C-->>B2: advise · execute · report
    end

    rect rgb(243, 238, 251)
        B1->>N: deliberate · decide · co-sign via SAS
        B2->>N: deliberate · decide · co-sign via SAS
        N-->>B1: record · bind (lex superior)
        N-->>B2: record · bind (lex superior)
        C->>N: attest (no signature) · report
        N-->>C: read · respond
    end

    rect rgb(255, 243, 226)
        B1->>W: query identity & mandate
        B2->>W: query identity & mandate
        W-->>B1: verified delegation chain
        W-->>B2: verified delegation chain
        W->>N: verified identities · delegation chain
        N-->>W: delegation / revocation commits
    end

    Note over W,N: both ledgers sync via rngit over Reticulum / LXMF
```

## 5. Ostrom design principles · level spans

```mermaid
sequenceDiagram
    participant L0 as L0 · Human
    participant L1 as L1 · Neighborhood Board
    participant L2 as L2 · District Bureau
    participant L3 as L3 · City Council
    participant L4 as L4 · Regional Congress
    participant L5 as L5 · State Senate
    participant L6 as L6 · Federal Parliament
    participant L7 as L7 · Continental Council
    participant L8 as L8 · Global Assembly
    Note over L0: P1 Clearly defined boundaries
    Note over L8: P1 Clearly defined boundaries
    Note over L1,L3: P2 Congruence with local conditions
    Note over L0,L1: P3 Collective choice · participation
    Note over L1,L8: P4 Accountable monitoring
    Note over L0: P5* Graduated sanctions (TBD)
    Note over L0,L6: P6 Accessible conflict resolution
    Note over L0,L7: P7 Right to organise
    Note over L0,L8: P8 Nested enterprises
```
