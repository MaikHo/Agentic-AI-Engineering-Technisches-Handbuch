# 03 – Prompt und Context Engineering

## Kontext ist eine konstruierte Datenstruktur

Ein Kontextbuilder ist ein Softwarebaustein, der Informationen für genau einen Modellaufruf zusammenstellt. Sinnvoll ist eine Unterscheidung zwischen festen Anweisungen, aktuellem Ziel, verifiziertem Zustand, Gesprächsverlauf, Retrieval und Tool-Metadaten. Die Anwendung sollte jede dieser Kategorien separat budgetieren und Herkunft markieren. Systemregeln dürfen nicht durch einen zu langen Suchtreffer verdrängt werden.

Ein einfacher Algorithmus reserviert zunächst Ausgabeplatz und feste Regeln. Anschließend werden die notwendigen Zustandsdaten und Tooldefinitionen hinzugefügt. Den Rest belegt eine nach Relevanz sortierte Auswahl von Quellen und Verlauf. Ist eine Pflichtinformation zu groß, muss der Host gezielt nachladen, zusammenfassen oder einen Fehler melden. Stilles Abschneiden kann insbesondere bei Anforderungen und Berechtigungen gravierende Folgen haben.

Zusammenfassungen dienen als abgeleitete Ansichten. Eine Task-ID, ein Teststatus oder eine bestätigte Architekturentscheidung sollten nicht ausschließlich darin stehen. Bewahre den Originalnachweis auf und verlinke ihn. Ein Modell kann bei der Verdichtung unbeabsichtigt Unsicherheiten in Tatsachen verwandeln. Ein strukturierter Zustand mit Feldern für Status, Beleg und offene Fragen vermindert dieses Risiko. Prompt Injection ist dabei keine reine Textformatfrage: auch perfekt markierte Daten können ein Modell beeinflussen. Die harte Grenze bleibt die externe Autorisierung.

## Architekturübersicht

```mermaid
flowchart TD
    Regeln --> Kontextbuilder
    Zustand --> Kontextbuilder
    Retrieval --> Kontextbuilder
    Kontextbuilder --> Modell
```

## Lernmodule

- [3.1 Nachrichtenrollen](01_Nachrichtenrollen.md)
- [3.2 Strukturierte Anweisungen](02_Strukturierte_Anweisungen.md)
- [3.3 Kontextverwaltung](03_Kontextverwaltung.md)
- [3.4 Context Compaction](04_Context_Compaction.md)
- [3.5 Projektanweisungen](05_Projektanweisungen.md)
- [3.6 Prompt Injection](06_Prompt_Injection.md)

## Kapitelprojekt



Nutze Templates/Arbeitsauftrag.md und evaluiere drei Promptvarianten gegen dieselben Akzeptanzkriterien.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://code.claude.com/docs/en/how-claude-code-works

- https://genai.owasp.org/llm-top-10/
