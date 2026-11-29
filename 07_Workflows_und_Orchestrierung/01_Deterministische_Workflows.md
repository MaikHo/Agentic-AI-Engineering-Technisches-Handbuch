# 7.1 Deterministische Workflows

## Technische Grundlagen und Funktionsweise

Deterministische Workflows besitzen vorab definierte Übergänge und Fehlerpfade. Ein Modell kann darin eine einzelne Klassifikations- oder Extraktionsaufgabe erledigen, ohne die Kontrolle über den Gesamtprozess zu übernehmen.

## Durchgerechnetes oder praktisches Beispiel

Eingangsdokument → Schemaextraktion → Validierung → Freigabe → Ablage. Bei ungültigem Schema verzweigt der Workflow zu einer manuellen Prüfung.

## Architekturentscheidungen, Grenzen und Risiken

Die Orchestrierung ist reproduzierbar, der Modellschritt muss es nicht sein. Versioniere Eingaben, Modell und Ausgaben.

## Technische Vertiefung

### Kontrollfluss und Datenfluss

Ein deterministischer Workflow beschreibt die Reihenfolge seiner Schritte durch Programmcode oder einen expliziten Graphen. Ein Modell kann innerhalb eines Schritts Text klassifizieren oder extrahieren; es bestimmt aber nicht frei die nächste Aktion. Der Kontrollfluss bleibt auch dann deterministisch, wenn einzelne Ergebnisse stochastisch sind. Der Vorteil liegt in der vorhersehbaren Fehlerbehandlung, begrenzten Berechtigungen und einfacheren Testbarkeit. Ein Workflow kann mit einer einfachen Sequenz beginnen und später Verzweigungen, parallele Zweige oder einen gerichteten azyklischen Graphen (DAG) verwenden.

```mermaid
flowchart LR
 A[Datei validieren] --> B[Text extrahieren]
 B --> C[Modell klassifiziert]
 C --> D{Schema gültig?}
 D -->|Ja| E[Ergebnis speichern]
 D -->|Nein| F[Fehlerwarteschlange]
```

In einem DAG darf ein Knoten erst starten, wenn seine erforderlichen Vorgängerartefakte verfügbar sind. Der Scheduler unterscheidet eine fachlich negative Klassifikation von einem technischen Fehler. Wiederholungen müssen auf Fehler beschränkt bleiben, die tatsächlich vorübergehend sein können. Ein ungültiges Eingabeformat wird durch mehrfaches Ausführen desselben Parsers nicht gültig.

### Beispiel: Dokumentverarbeitung

Ein Import verarbeitet zuerst Dateihash und Format, extrahiert danach Text, berechnet Embeddings und aktualisiert den Index. Jeder Schritt erhält ein versionsgebundenes Artefakt. Bei einer Änderung des Embedding-Modells müssen nur die dafür abhängigen Schritte erneut ausgeführt werden. Das System muss nicht sämtliche Entscheidungen durch ein Modell treffen. Eine einfache Codepipeline genügt, solange Reihenfolge und Fehlerfälle bekannt sind. Ein Workflow-Engine wird dann interessant, wenn Zustände über Prozessneustarts, lange Wartezeiten oder mehrere Worker hinweg verwaltet werden müssen.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Muss ein Workflow durch ein LLM geplant werden?** Bei einer festen Datenpipeline sind Eingaben, Transformationsschritte und erwartete Ausgaben oft bekannt. Ein gewöhnlicher Scheduler kann diese Schritte günstiger und nachvollziehbarer ausführen. Ein Modell ist nur dort nötig, wo beispielsweise unstrukturierter Text interpretiert werden muss. Wenn sich der Ablauf regelmäßig aufgrund unbekannter Befunde ändert, kann eine agentische Teilphase hinzugefügt werden. Prüfe, ob die Reihenfolge unabhängig vom Modell in einem Integrationstest reproduzierbar bleibt. Bei einem Fehler soll der Workflow erkennen, welche Artefakte gültig und welche Schritte erneut notwendig sind. Eine einzige monolithische Funktion kann für kleine Aufgaben ausreichend sein; ein DAG und persistente Zustände werden erst bei entsprechenden Abhängigkeiten oder Wiederaufnahme-Anforderungen benötigt.

## Verständnisfrage mit Musterlösung

Wo sollte eine fehlende Pflichtspalte geprüft werden? Lösung: in einem deterministischen Validator.

## Vertiefungsaufgabe

Modelliere Analyze, Implement, Test und Review als Zustände; ein fehlgeschlagener Test darf nicht zu Done führen.

[Kapitelübersicht und Quellen](README.md)
