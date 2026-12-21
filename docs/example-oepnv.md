# Beispielprozess · ÖPNV im R38ET-Rätesystem

Mermaid-Flowchart des konkreten Beispiels „Unentgeltlicher öffentlicher Nahverkehr“
über die vertikalen Râteebenen L1–L4. Die fünf Phasen entsprechen den Schaubildern:

1. **Phase 1 · Vorschlag-Transport:** Initiative startet an der Basis (L1) und wandert schrittweise über L2 und L3 zum regionalen Rat (L4).
2. **Phase 2 · Optionen-Ausarbeitung:** Level-4-Rat und Komitee „Öffentlicher Nahverkehr“ arbeiten gemeinsam konkrete Abstimmungsoptionen aus (Kopplung).
3. **Phase 3 · Optionen-Rückfluss:** Die erarbeiteten Optionen fließen direkt zurück an die Basis (L1).
4. **Phase 4 · Basis-Abstimmung:** Die Basis stimmt ab; das Ergebnis geht direkt an das Komitee und wird an den regionalen Rat gemeldet.
5. **Phase 5 · Beschluss-Ausführung:** Das Komitee setzt die Entscheidung um (Fahrplan, Betrieb, Netz) und berichtet das Ergebnis.

L0 · Human ist die Grundlage: Menschen sind Mitglied („is member of“) der Basis auf Level 1.

```mermaid
flowchart TD
    subgraph L0["Level 0 · Human"]
        HUMAN["L0 · Human<br/>Menschen · Grundlage, kein Rat"]
    end

    subgraph L1["Level 1 · Basis (Bürger:innen)"]
        INIT["Basis-Initiative<br/>Vorschlag aus der Nachbarschaft"]
        VOTE["Basis-Abstimmung<br/>alle Bürger:innen"]
    end

    subgraph L2["Level 2 · Level-2-Rat"]
        C2["Level-2-Rat"]
    end

    subgraph L3["Level 3 · Level-3-Rat"]
        C3["Level-3-Rat"]
    end

    subgraph L4["Level 4 · Regionaler Kongress & Komitee"]
        RC["Level-4-Rat<br/>Regionaler Kongress"]
        COMM["Komitee 'Öffentlicher Nahverkehr'<br/>Fachthema Verkehr"]
        IMPL["Technische Umsetzung<br/>Fahrplan · Betrieb · Netz"]
    end

    INIT -->|"Phase 1 · Vorschlag wandert schrittweise hoch"| C2
    C2 -->|"Phase 1 · Vorschlag-Transport"| C3
    C3 -->|"Phase 1 · Vorschlag-Transport"| RC

    RC <-->|"Phase 2 · Kopplung:<br/>Rat und Komitee arbeiten Optionen aus"| COMM

    COMM -->|"Phase 3 · Optionen-Rückfluss<br/>direkt zur Basis"| VOTE

    VOTE -->|"Phase 4 · Abstimmungsergebnis<br/>direkt an das Komitee"| COMM
    VOTE -.->|"Phase 4 · Ergebnisbericht"| RC

    COMM -->|"Phase 5 · bindender Beschluss"| IMPL
    IMPL -.->|"Vollzugsmeldung / Ergebnisbericht"| RC

    HUMAN -->|"is member of"| L1

    %% Phasen farbig: Linie + Edge-Label
    linkStyle 0,1,2 stroke:#2B6CB0,stroke-width:2.2px,color:#2B6CB0
    linkStyle 3 stroke:#7C3AED,stroke-width:2.2px,color:#7C3AED
    linkStyle 4 stroke:#0F766E,stroke-width:2.2px,color:#0F766E
    linkStyle 5,6 stroke:#C8641E,stroke-width:2.2px,color:#C8641E
    linkStyle 7,8 stroke:#9F1239,stroke-width:2.2px,color:#9F1239

    classDef Human fill:#FDEDE9,stroke:#C9362B,stroke-width:1.8px,color:#7A1F18
    class HUMAN Human
```
