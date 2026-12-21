# R38ET · Meta Sequence: Human, Board, Committee, Ledger

Sequence-diagram variant of the [meta relationships chart](meta-relationships.md):
the same paired calls and responses, ordered as a conversation between the five
participants.

```mermaid
sequenceDiagram
    autonumber
    participant H as Human · L0
    participant B as Boards · L1–L8
    participant C as Committee · L=n
    participant W as /wot · ledger
    participant N as /norms · ledger

    Note over H,B: Seats — L1 all citizens sit · L(n) co-chairs sit in board L(n+1)

    rect rgb(253, 237, 233)
        H->>B: propose · vote · mandate · sit in L1
        B-->>H: call vote · decide · report · recall
        H->>C: serve · query
        C-->>H: advise · prepare options · report
        H->>W: attest · relocate · remove (SAS)
        W-->>H: verify identity · confirm admission
        H->>N: propose · sign · ratify
        N-->>H: answer query · bind
    end

    rect rgb(234, 242, 251)
        B->>C: mandate · instruct · recall
        C-->>B: advise · execute · report
    end

    rect rgb(243, 238, 251)
        B->>N: deliberate · decide · co-sign via SAS
        N-->>B: record · bind (lex superior)
        C->>N: attest (no signature) · report
        N-->>C: read · respond
    end

    rect rgb(255, 243, 226)
        B->>W: query identity & mandate
        W-->>B: verified delegation chain
        W->>N: verified identities · delegation chain
        N-->>W: delegation / revocation commits
    end

    Note over W,N: both ledgers sync via rngit over Reticulum / LXMF
```

**Reading the sequence**

1. **Seats:** the L1 Plenum Council is open to all citizens; the co-chairs of level L(n)
   take the seats in the board of level L(n+1).
2. **Human calls:** propose / call vote against the board; serve / advise with the
   committee; SAS-attest / confirm admission against `/wot`; propose / bind against `/norms`.
3. **Board ↔ Committee:** mandate, instruct, recall ⇄ advise, execute, report.
4. **Ledger calls:** board decisions are recorded and bound (*lex superior*); committee
   attestations are read and answered; `/wot` identities and delegation chain flow into
   `/norms`, while delegation and revocation commits flow back.
5. **Sync:** both ledgers replicate via `rngit` over Reticulum / LXMF.
