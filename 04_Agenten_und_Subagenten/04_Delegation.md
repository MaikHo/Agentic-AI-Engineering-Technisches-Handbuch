# 4.4 Delegation

## Technische Grundlagen und Funktionsweise

Delegation übergibt einen abgegrenzten Teilauftrag samt Eingaben, Rechten, Budget und erwartetem Ergebnis. Ein Subagent mit eigenem Kontext kann große Dokumente durchsuchen, ohne den Hauptkontext mit Rohdaten zu füllen. Rückgaben sollten Quellen und Unsicherheiten enthalten.

## Durchgerechnetes oder praktisches Beispiel

Ein Suchagent meldet drei relevante Dateipfade mit Zeilenbereichen und begründet die Auswahl. Der Hauptagent lädt nur die notwendigen Stellen selbst nach.

## Architekturentscheidungen, Grenzen und Risiken

Zusammenfassungen können entscheidende Details auslassen. Parallele Subagenten dürfen nicht unkoordiniert dieselben Dateien ändern.

## Technische Vertiefung

### Delegation und Kontextisolation

Bei einer Delegation erhält ein Subagent eine begrenzte Teilaufgabe, etwa die Suche nach Aufrufern einer Schnittstelle. Der Hauptagent muss nicht jede gelesene Datei und jede Zwischenausgabe übernehmen. Stattdessen erhält er ein kompaktes Ergebnis mit Fundstellen, Belegen, offenen Unsicherheiten und gegebenenfalls Referenzen auf größere Artefakte. So kann Delegation die Kontextlast des Hauptagenten verringern. Die Gesamtkosten können trotzdem steigen, da der Subagent eigene Systemregeln und Eingabedaten benötigt.

```mermaid
sequenceDiagram
 participant P as Hauptagent
 participant S as Subagent
 participant R as Repository
 P->>S: Teilauftrag, Scope, Budget
 S->>R: Lesende Suche
 R-->>S: Fundstellen
 S-->>P: Befund und Belegreferenzen
 P->>R: Stichprobe verifizieren
```

Der Auftrag muss genug Kontext enthalten, um die Teilfrage eigenständig zu beantworten. Zu wenig Kontext führt zu falschen Annahmen; zu viel Kontext hebt den Vorteil der Isolation auf. Begrenze Rekursion und Anzahl gleichzeitig gestarteter Subagenten. Ein Subagent darf keine zusätzlichen Rechte erhalten, nur weil ein Modell ihn aufruft. Seine effektive Policy muss der Host überprüfen; Agentensysteme unterscheiden sich darin, wie Rechte vererbt oder separat konfiguriert werden.

**Praktischer Vergleich:** Lass zunächst den Hauptagenten allein eine Repositoryanalyse durchführen. Verwende dann einen Subagenten ausschließlich für die Symbolsuche. Vergleiche Hauptagenten-Kontextverbrauch, Gesamttokens, Laufzeit und Vollständigkeit der Treffer. Delegation ist besonders sinnvoll bei umfangreichen, weitgehend unabhängigen Suchaufgaben, weniger bei kleinen Aufgaben, deren vollständiger Kontext bereits vorhanden ist.

## Technische Diagnose und Entscheidung

**Diagnose: Der Hauptagent erhält unbrauchbare Subagenten-Ergebnisse.** Eine vage Aufgabe wie „Recherchiere das Projekt“ erzeugt häufig umfangreiche Zusammenfassungen ohne konkrete Belege. Formuliere stattdessen eine Frage, einen Suchbereich und das erwartete Format. Ein brauchbarer Befund enthält Pfad, Symbol oder Dokumentabschnitt, beobachtete Tatsache und Unsicherheit. Der Hauptagent kann große Ausgaben über Artefaktreferenzen nachladen. Prüfe auch, ob der Subagent ausreichende Informationen für seine Teilfrage erhalten hat. Bei einer architekturweiten Entscheidung benötigt er möglicherweise die relevante Spezifikation, nicht nur einen zufälligen Codeausschnitt. Wenn ein delegierter Auftrag mehrere voneinander abhängige Entscheidungen enthält, ist eine direkte Bearbeitung durch den Hauptagenten oft sinnvoller als zusätzliche Kommunikation.

## Verständnisfrage mit Musterlösung

Welche Informationen benötigt ein delegierter Testauftrag? Lösung: Ziel, Testbefehl, erlaubter Arbeitsbereich, Timeout und Rückgabeformat.

## Vertiefungsaufgabe

Übergebe Task-ID, Dateipfade, Suchfrage und erwartete Fundstellen; lasse keine vollständigen Logs in den Hauptkontext kopieren.

[Kapitelübersicht und Quellen](README.md)
