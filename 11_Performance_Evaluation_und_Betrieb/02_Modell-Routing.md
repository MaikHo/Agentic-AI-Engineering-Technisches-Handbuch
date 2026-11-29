# 11.2 Modell-Routing

## Technische Grundlagen und Funktionsweise

Modell-Routing ordnet Aufgaben geeigneten Modellen zu. Kriterien sind Fähigkeiten, Qualität, Kosten, Latenz, Datenklasse und Verfügbarkeit. Ein deterministischer Router kann einfache Regeln verwenden; ein lernender Router braucht eigene Evaluation.

## Durchgerechnetes oder praktisches Beispiel

Klassifikation läuft auf einem kleinen Modell, komplexer Code auf einem stärkeren Modell. Vertrauliche Inhalte dürfen nur an erlaubte Endpunkte. Bei Schemafehlern erfolgt ein begrenzter Fallback.

## Architekturentscheidungen, Grenzen und Risiken

Fallback kann Kosten und Latenz erhöhen; Datenregeln dürfen niemals durch einen Fallback umgangen werden.

## Technische Vertiefung

### Routing nach Fähigkeiten und Datenklassen

Ein Modellrouter entscheidet, welche Inferenzinstanz einen Auftrag erhält. Zunächst müssen harte Kriterien erfüllt sein: Datenklasse, zulässiger Provider, benötigte Kontextgröße, Tool-Unterstützung und Ausgabeformat. Erst danach können weiche Kriterien wie erwartete Qualität, Latenz und Preis optimiert werden. Diese Reihenfolge verhindert, dass ein günstiger oder gerade verfügbarer Dienst unerlaubte Daten erhält. Der Router sollte für jede Entscheidung einen nachvollziehbaren Grund speichern.

```mermaid
flowchart TD
 Q[Auftrag und Datenklasse] --> F[Zulässige Modelle filtern]
 F --> C[Benötigte Fähigkeiten filtern]
 C --> R[Qualität, Kosten, Latenz bewerten]
 R --> M[Modell ausführen]
 M --> V{Ergebnis gültig?}
 V -->|Ja| A[Akzeptieren]
 V -->|Nein| B[Begrenzter zulässiger Fallback]
```

### Eskalationsstrategie

Eine einfache Klassifikation kann auf einem kleinen Modell laufen. Bei ungültiger Ausgabe oder nicht ausreichendem Ergebnis ist ein stärkeres Modell als Fallback möglich. Der Erfolg der Eskalation muss objektiv überprüft werden, etwa durch Schema und Fachregeln. Eine Modell-Selbsteinschätzung allein ist dafür ungeeignet. Wiederholte Eskalation kann ein Zeichen dafür sein, dass der Router die Aufgabe falsch einordnet oder der Prompt unklar ist.

Verwende für die erste Version eine nachvollziehbare Entscheidungstabelle statt eines zusätzlichen lernenden Routers. Ein statistisch trainierter Router benötigt repräsentative Aufgabendaten und eigene Überwachung, da Modellupdates die relative Leistung verändern können. Vergleiche beide Varianten hinsichtlich Kosten pro akzeptiertem Ergebnis. Bei Ausfall aller zulässigen Modelle muss ein Auftrag kontrolliert zurückgestellt oder als nicht ausführbar gemeldet werden.

## Technische Diagnose und Entscheidung

**Diagnose: Der Router wählt regelmäßig ein unnötig teures Modell.** Prüfe, welche Merkmale zu dieser Auswahl führen. Eine große Eingabemenge bedeutet nicht zwingend hohe fachliche Schwierigkeit; sie kann durch gezieltes Retrieval reduziert werden. Eine kleine Aufgabe mit komplexen Sicherheitsanforderungen kann dagegen bestimmte Fähigkeiten oder eine besondere Ausführungsumgebung benötigen. Trenne Daten- und Fähigkeitsfilter von der Kostenoptimierung. Nutze eine repräsentative Aufgabegruppe und ermittle, welche Modelle tatsächlich die Akzeptanzbedingungen erfüllen. Definiere für einfache Fälle ein günstiges Standardmodell und einen klar begrenzten Eskalationspfad. Nach Modellupdates muss die Entscheidungstabelle erneut evaluiert werden. Wenn ein günstiges Modell sehr häufig eskaliert, kann der direkte Einsatz eines stärkeren Modells wirtschaftlicher sein. Ein Fallback darf niemals die erlaubte Datenklasse oder Tool-Policy umgehen.

## Verständnisfrage mit Musterlösung

Ein erlaubtes lokales Modell ist offline. Lösung: nur auf einen ebenfalls erlaubten Provider ausweichen oder Auftrag zurückstellen.

## Vertiefungsaufgabe

Route Extraktion an ein kleines Modell und eskaliere bei Schemafehler; verhindere Cloud-Fallback für vertrauliche Daten.

[Kapitelübersicht und Quellen](README.md)
