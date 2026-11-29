# 3.3 Kontextverwaltung

## Technische Grundlagen und Funktionsweise

Context Engineering ist die Auswahl und Anordnung der Informationen, die eine Modellanfrage erhält. Neben Chat-Historie zählen Tool-Schemata, Suchtreffer, Projektregeln und Zustandsdaten. Ein Budgetmanager sollte feste Regeln schützen und variable Dokumente nach Relevanz auswählen.

## Durchgerechnetes oder praktisches Beispiel

Bei 16000 Tokens Gesamtbudget reserviere 2000 für Ausgabe, 2000 für Regeln und Tools, 4000 für Verlauf und 8000 für Retrieval. Wenn Retrieval weniger braucht, kann der Rest umverteilt werden.

## Architekturentscheidungen, Grenzen und Risiken

Relevanzschätzung kann entscheidende Details verlieren. Quellenreferenzen und gezieltes Nachladen sind robuster als wahlloses Abschneiden.

## Technische Vertiefung

### Kontext als begrenzte Arbeitsressource

Context Engineering umfasst die Auswahl, Anordnung, Aktualisierung und Herkunftskennzeichnung der Informationen, die ein Modell pro Aufruf erhält. In einem Agentensystem konkurrieren Systemregeln, Tool-Schemata, Gespräch, Retrieval, Arbeitszustand und Ausgabe um ein begrenztes Budget. Die Aufgabe des Context Builders ist deshalb vergleichbar mit einer Abfrageplanung: Er entscheidet, welche Informationen jetzt relevant sind und welche erst bei Bedarf geladen werden. Eine Datei, die für die letzte Aufgabe wichtig war, muss nicht bei jedem weiteren Aufruf erneut übertragen werden.

```mermaid
flowchart TD
 P[Unveränderliche Regeln] --> B[Context Builder]
 G[Aktuelles Ziel] --> B
 S[Persistenter Task-Zustand] --> B
 R[Relevante Belege] --> B
 H[Relevante Dialoghistorie] --> B
 B --> T[Tokenbudget prüfen]
 T --> M[Modellrequest]
```

Ein praktikables Verfahren reserviert zunächst Platz für die Antwort und nicht verhandelbare Regeln. Danach werden die aktuelle Aufgabe und ihre bestätigten Randbedingungen aufgenommen. Aus dem Arbeitszustand kommen nur die für den nächsten Schritt relevanten Daten. Retrieval liefert kurze Belegstellen; vollständige Dateien bleiben über Referenzen abrufbar. Der Host muss erkennen, wenn selbst der obligatorische Kontext nicht in das Modelllimit passt. In diesem Fall ist die Aufgabe aufzuteilen oder ein geeignetes anderes Modell zu wählen, statt Sicherheitsregeln zu kürzen.

### Messung

Erfasse pro Segment Tokenzahl, Herkunft, Zeitpunkt und Grund der Aufnahme. Vergleiche zwei Verfahren: komplette Historie und zustandsbasierte Auswahl. Messe Qualität, Input-Tokens, Latenz und Anzahl notwendiger Nachfragen. Die günstigere Variante ist nicht immer die kürzere: Wenn fehlender Kontext zu fünf erneuten Dateiabrufen führt, kann ein längerer initialer Kontext effizienter sein. Kontextverwaltung benötigt deshalb ein empirisches Feedback, nicht ausschließlich eine feste Maximalzahl.

## Technische Diagnose und Entscheidung

**Diagnose: Der Agent kennt eine bereits getroffene Entscheidung nicht mehr.** Kontrolliere, ob sie überhaupt im aktuellen Request vorhanden ist. Eine persistente Entscheidung kann außerhalb des Dialogs gespeichert sein, ohne vom Context Builder geladen zu werden. Prüfe zusätzlich ihren Geltungsbereich und Versionsstand. Wenn mehrere widersprüchliche Versionen gleichzeitig in den Kontext gelangen, muss die gültige Version eindeutig erkennbar sein. Eine gezielte Nachladung der Originalquelle ist besser als ein immer längerer Dialog. Erstelle einen Test, in dem eine Entscheidung zu Beginn getroffen, anschließend korrigiert und viele Schritte später erneut benötigt wird. Die korrekte Antwort muss auf der gültigen Entscheidung basieren. Der Test sollte Kontextauswahl und Modellverhalten getrennt beurteilen.

## Verständnisfrage mit Musterlösung

Was passiert bei 9000 Retrieval-Tokens? Lösung: nach Ranking kürzen oder gezielt zusammenfassen, statt das Gesamtbudget zu überschreiten.

## Vertiefungsaufgabe

Wähle zuerst Architekturregeln, dann betroffene Dateien und zuletzt gezielte Suchresultate; begrenze jedes Toolresultat.

[Kapitelübersicht und Quellen](README.md)
