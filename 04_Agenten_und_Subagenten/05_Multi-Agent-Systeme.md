# 4.5 Multi-Agent-Systeme

## Technische Grundlagen und Funktionsweise

Multi-Agent-Systeme verteilen Arbeit auf mehrere logisch getrennte Akteure. Häufige Muster sind Fan-out/Fan-in, Supervisor und gemeinsamer Task-Speicher. Kommunikation erfolgt über Nachrichten oder persistente Artefakte; ein globaler Chat ist kein konsistenter Datenspeicher.

## Durchgerechnetes oder praktisches Beispiel

Drei Analyseagenten prüfen Sicherheit, Performance und API-Verträge parallel. Ein Aggregator vereinigt Befunde nach Datei und Fehlerklasse, führt aber keine Mehrheitsabstimmung über technische Wahrheit durch.

## Architekturentscheidungen, Grenzen und Risiken

Agentenantworten sind korreliert, besonders bei identischem Modell und Kontext. Mehr Agenten bedeuten nicht automatisch unabhängige Evidenz.

## Technische Vertiefung

### Topologien und Kommunikation

Ein Multi-Agent-System kann als Supervisor-Worker-Struktur, als Pipeline oder als Gruppe gleichberechtigter Agenten organisiert sein. Bei einer Pipeline erzeugt jede Stufe ein klar definiertes Artefakt für die nächste. Ein Supervisor verteilt Aufgaben dynamisch und führt Ergebnisse zusammen. Gleichberechtigte Agenten können sich gegenseitig Nachrichten senden, was flexible Zusammenarbeit ermöglicht, aber Terminierung und Verantwortlichkeit erschwert. Ein Agentenschwarm ist nicht automatisch ein Ersatz für einen gewöhnlichen Workflow.

Parallelität lohnt sich, wenn Teilaufgaben unabhängig sind. Zwei Agenten können unterschiedliche Dokumentgruppen analysieren, ohne sich zu beeinflussen. Zwei gleichzeitig schreibende Agenten im selben Arbeitsverzeichnis benötigen dagegen koordinierte Schreibrechte oder isolierte Arbeitskopien. Selbst wenn Git einen Merge technisch durchführen kann, kann ein fachlicher Konflikt zwischen den Änderungen bestehen. Ein gemeinsamer Task-Store benötigt atomare Zustandsübergänge und klare Eigentümerschaft.

### Ergebnisaggregation

Ein Supervisor sollte nicht lediglich Mehrheitsentscheidungen treffen. Jeder Befund benötigt Herkunft, Geltungsbereich und Validierungsstatus. Widersprüchliche Aussagen werden als Konflikt gespeichert und anhand der ursprünglichen Quelle überprüft. Wenn die Teilaufgaben verschiedene Bereiche bearbeiten, kann eine vollständige Zusammenführung wichtiger als ein Mehrheitsvotum sein. Verwende ein standardisiertes Ergebnisobjekt und einen deterministischen Reducer für einfache Aggregationen. Für semantische Zusammenfassungen kann ein Modell eingesetzt werden, die Rohbefunde bleiben erhalten.

Ein Lasttest muss sowohl gleichzeitig laufende Worker als auch deren Modellrequests betrachten. Fünf parallel startende Agenten können an einer GPU oder einem Rate Limit serialisiert werden. Mehr nominelle Parallelität garantiert deshalb keinen höheren Durchsatz.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Drei Agenten sollen unterschiedliche Module ändern.** Prüfe zunächst, ob ihre Aufgaben wirklich unabhängig sind. Wenn alle dieselbe öffentliche Schnittstelle verändern, benötigen sie eine gemeinsame freigegebene Vertragsdefinition. Isolierte Worktrees verhindern direkte Überschreibung, aber nicht unterschiedliche Interpretationen der Schnittstelle. Ein Supervisor kann die Abhängigkeiten als Tasks modellieren und die Implementierung erst nach Abschluss der Vertragsdefinition starten. Anschließend werden Änderungen in definierter Reihenfolge integriert und gemeinsam getestet. Für vollständig unabhängige Dokumentanalysen ist dagegen parallele Bearbeitung einfach möglich. Verwende einen gemeinsamen Ergebnisvertrag, damit widersprüchliche Befunde nicht untergehen. Miss den tatsächlichen Gesamtdurchsatz unter denselben Modellserverlimits. Parallel gestartete Agenten können andernfalls nur zusätzliche Queueing-Zeit verursachen.

## Verständnisfrage mit Musterlösung

Wie vermeidet man Schreibkonflikte? Lösung: getrennte Workspaces, Eigentümerschaft oder optimistische Versionsprüfung.

## Vertiefungsaufgabe

Nutze getrennte Worktrees und einen Integrationsschritt; vergleiche Gesamtlaufzeit und Fehlerquote mit einem Einzelagenten.

[Kapitelübersicht und Quellen](README.md)
