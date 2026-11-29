# 11.4 Observability

## Technische Grundlagen und Funktionsweise

Observability verbindet strukturierte Logs, Metriken und Traces. Ein Agenten-Trace verknüpft Modellaufrufe, Tool-Calls, Policy-Entscheidungen und Task-Übergänge. Korrelation über IDs ist wichtiger als lange unstrukturierte Chatlogs.

## Durchgerechnetes oder praktisches Beispiel

Ein Trace enthält `run_id`, `step_id`, Modell-ID, Eingabe-/Ausgabetokens, Toolname, Laufzeit und Status. Sensible Inhalte werden nicht standardmäßig mitgeloggt.

## Architekturentscheidungen, Grenzen und Risiken

Vollständige Prompt-Logs erleichtern Debugging, erhöhen aber Datenschutzrisiko und Speicherbedarf. Sampling darf kritische Audit-Ereignisse nicht verlieren.

## Technische Vertiefung

### Signale für die Ursachenanalyse

Logs dokumentieren einzelne Ereignisse, Metriken aggregieren Messwerte und Traces verbinden zusammengehörige Arbeitsschritte. Ein Agentenlauf kann einen Root-Span besitzen, unter dem Kontextaufbau, Retrieval, Modellaufrufe, Tool-Ausführung und Validierung als Child-Spans erscheinen. Jeder Span enthält Zeit, Status und ausgewählte Attribute. Für parallele Subagenten ermöglichen gemeinsame Trace-IDs und geeignete Verknüpfungen die Rekonstruktion des Ablaufs. Ein reines Chatprotokoll enthält diese Struktur häufig nicht.

```mermaid
flowchart TD
 R[Run-Trace] --> C[Context Build]
 R --> M[Model Call]
 R --> T[Tool Call]
 T --> P[Policy Check]
 T --> E[Execution]
 R --> V[Validation]
```

### Metriken und Datenschutz

Geeignete Metriken sind Anfragen pro Zeit, aktive Runs, Warteschlangenlänge, p50/p95/p99-Latenz, Tokens pro Modellaufruf, Tool-Fehler und Task-Erfolgsrate. Hohe Kardinalität entsteht, wenn jede Run-ID oder Benutzer-ID als Metriklabel verwendet wird; das erhöht Speicher- und Abfrageaufwand. Solche IDs gehören normalerweise in Traces oder Logs. Modell- und Tooltypen mit begrenzter Wertemenge eignen sich besser als Labels. Vertraulicher Promptinhalt sollte nicht standardmäßig in Telemetrie landen. Audit-Ereignisse wie abgelehnte kritische Aktionen benötigen eine eigene Aufbewahrungsstrategie.

Ein Fehlerexperiment simuliert einen langsamen Retrievaldienst, einen Modell-Timeout und einen fehlgeschlagenen Tool-Aufruf. Prüfe, ob die Ursache anhand der Telemetrie unterscheidbar ist. Die Messung der Gesamtlatenz allein reicht nicht, weil dieselbe Dauer durch sehr unterschiedliche Engpässe entstehen kann. Referenz: [OpenTelemetry Documentation](https://opentelemetry.io/docs/).

## Technische Diagnose und Entscheidung

**Diagnose: Die Gesamtzeit einer Aufgabe verdoppelt sich nach einem Update.** Vergleiche Traces aus einem bekannten vorherigen Lauf mit dem aktuellen Stand. Stelle fest, ob mehr Modellaufrufe erfolgen, Tool-Antworten größer sind, Retrieval länger dauert oder neue Queueing-Zeit entsteht. Eine Modellversion kann bei gleichem Prompt eine andere Anzahl von Schritten auslösen. Wenn ein Trace nur den finalen HTTP-Request zeigt, bleibt dieser Effekt unsichtbar. Instrumentiere daher auch Zustandsübergänge und einzelne Modellentscheidungen auf Ereignisebene. Halte Versionsinformationen der beteiligten Komponenten in geeigneten Metadaten fest. Verzichte auf unkontrolliert hohe Kardinalität bei Metriken und speichere keine vollständigen vertraulichen Prompts als Standard. Mit einer gezielten Messreihe lässt sich entscheiden, ob ein Rollback, eine Promptänderung oder die Optimierung eines Backenddienstes angemessen ist.

## Verständnisfrage mit Musterlösung

Wie lokalisierst du hohe Latenz? Lösung: Span-Zeiten für Retrieval, Prefill/Modell, Tools und Queue vergleichen.

## Vertiefungsaufgabe

Erfasse run_id, step_id, Dauer, Status und Tokenverbrauch ohne vollständige Prompts.

[Kapitelübersicht und Quellen](README.md)
