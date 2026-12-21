# R38ET · Process Sequence Overview

Compact sequence-diagram view of the core R38ET processes: join WoT, join board,
become co-chair, join committee, propose norm, and recall / leave. Each block is one
process; the same participants recur across all of them.

```mermaid
sequenceDiagram
    autonumber
    participant H as Human
    participant M as Existing member
    participant B as Board
    participant C as Committee
    participant W as /wot ledger
    participant N as /norms ledger

    rect rgb(255, 243, 226)
        Note over H,W: 1 · Join WoT
        H->>M: meet in person · request attestation
        M->>H: SAS commit (nonce : pubkey)
        H->>M: SAS commit
        M->>H: reveal · compare 6-digit code
        H->>M: reveal · confirm match
        M->>W: signed attestation (subject, sas_hash, board_tile, signature)
        W-->>H: verify signature · is_admitted = true
    end

    rect rgb(233, 245, 236)
        Note over H,W: 2 · Join board (BoardTile)
        H->>B: request to join · BoardTile
        B->>H: in-person SAS handshakes
        B->>B: board quorum reached
        B->>W: relocation / admission record
        W-->>H: membership confirmed · GhaTile anchored
    end

    rect rgb(234, 242, 251)
        Note over H,N: 3 · Become co-chair (L(n) → seat in L(n+1))
        H->>B: stand for co-chair
        B->>H: call vote
        H->>B: vote
        B->>B: quorum reached · elect co-chairs
        B->>N: delegation commit (imperative mandate)
        B->>H: mandate co-chair
        Note over H,B: co-chairs of L(n) sit in board L(n+1) → cascade L8
    end

    rect rgb(243, 238, 251)
        Note over H,B: 4 · Join committee (L=n)
        H->>C: query / volunteer for domain committee
        C-->>B: request mandate
        B->>C: mandate seat · instruct
        C-->>H: seat confirmed
        B->>N: mandate / delegation commit
        Note over B,C: board can recall committee any time
    end

    rect rgb(253, 237, 233)
        Note over H,N: 5 · Propose norm
        H->>H: draft norm · level L1–L8
        opt optional validation
            H->>H: catala check · NormLinter (flag → recall to author)
        end
        H->>B: proposal branch · signed draft commits
        B->>B: deliberate · quorum (51% / 2/3 / 100%)
        B->>H: call vote
        H->>B: vote
        B->>B: co-chairs SAS co-sign
        B->>N: signed decision commit · merge into /norms
        N-->>B: canonical HEAD · lex superior / subsidiarity
        C-->>N: attest outcome (no address, no signature)
    end

    rect rgb(240, 240, 240)
        Note over H,W: 6 · Recall / leave
        B->>C: recall committee member
        B->>N: recall commit · runs downward
        H->>W: remove / relocate leave (board quorum + handshakes)
        W-->>H: admission revoked / BoardTile changed · GhaTile freed
    end
```

**Process notes**

1. **Join WoT:** simple A ↔ B SAS handshake; the member signs an attestation, `/wot`
   records it and confirms `is_admitted = true`.
2. **Join board:** joining a `BoardTile` requires the board quorum plus in-person SAS
   handshakes; the relocation/admission record is written to `/wot`.
3. **Become co-chair:** the board calls a vote, elects co-chairs, records the imperative
   mandate as a delegation commit, and the co-chairs take the seats in the next board
   (cascade L1 → … → L8).
4. **Join committee:** a human queries a domain committee, the board mandates the seat and
   instructs the committee; the board may recall the committee at any time.
5. **Propose norm:** draft at level L1–L8, optional `catala` / NormLinter validation
   (conflict flag recalls to the author), proposal branch, deliberation, quorum following
   reversibility, co-chair SAS co-signature, signed decision commit into `/norms`;
   committee attests without address or signature.
6. **Recall / leave:** recall runs downward from the mandating board and is recorded as a
   commit; removal/relocation uses the board quorum plus handshakes and frees the
   `GhaTile` on removal.
