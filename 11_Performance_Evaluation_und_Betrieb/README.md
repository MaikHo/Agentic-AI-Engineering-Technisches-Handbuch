# 11 – Performance, Evaluation und Betrieb

## Messbare Qualität und Ressourcenplanung

Ein Benchmark sollte das tatsächliche Einsatzprofil abbilden. Für einen Entwicklungsagenten gehören dazu kleine Änderungen, Fehlersuche, Recherche und Aufgaben, die abgelehnt werden müssen. Für einen RAG-Dienst werden zusätzlich Fragen mit bekannten Belegstellen sowie unbeantwortbare Fragen benötigt. Vor der Durchführung werden Eingaben, Kriterien und Budget festgelegt, damit ein günstiges Ergebnis nicht durch nachträglich veränderte Regeln entsteht.

Erfolgsrate, p50/p95-Latenz, Tokens pro akzeptiertem Ergebnis, Tool-Fehler und Sicherheitsereignisse beschreiben verschiedene Eigenschaften. Ein Mittelwert verschleiert seltene extreme Laufzeiten; ein hoher Durchsatz kann mit schlechter Einzellatenz verbunden sein. Bei wenigen Stichproben sind Unterschiede möglicherweise zufällig. Wiederholungen, gleiche Testdaten und dokumentierte Modellversionen helfen bei der Einordnung. Modellupdates können Qualität verändern, selbst wenn die API gleich bleibt.

Für lokale Ressourcenplanung unterscheidet man Gewichte, KV-Cache, temporäre Aktivierungen und Runtime-Overhead. Eine grobe Speicherrechnung dient als erste Grenze; Messungen unter realer Parallelität sind unverzichtbar. Bei gehosteter Inferenz müssen neben Modellkosten auch Tools, Infrastruktur und manuelle Prüfung betrachtet werden. Eine sinnvolle Optimierung reduziert Kosten pro akzeptierter Aufgabe, nicht nur Kosten pro Token. Monitoring sollte Datenminimierung berücksichtigen: strukturierte Metadaten sind oft ausreichend, vollständige Prompts sollten nur kontrolliert gespeichert werden.

## Architekturübersicht

```mermaid
flowchart TD
    Aufgaben --> Läufe --> Metriken --> Evaluation --> Entscheidung
    Läufe --> Trace
```

## Lernmodule

- [11.1 Tokenoptimierung](01_Tokenoptimierung.md)
- [11.2 Modell-Routing](02_Modell-Routing.md)
- [11.3 Hardware](03_Hardware.md)
- [11.4 Observability](04_Observability.md)
- [11.5 Evaluation](05_Evaluation.md)
- [11.6 Kosten](06_Kosten.md)

## Kapitelprojekt



Erstelle eine CSV mit Laufzeit, Tokenverbrauch, Erfolg und Fehlerklasse. Definiere vor dem Vergleich Freigabeschwellen.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://opentelemetry.io/docs/

- https://learn.microsoft.com/agent-framework/overview
