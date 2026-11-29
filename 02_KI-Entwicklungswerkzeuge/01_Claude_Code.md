# 2.1 Claude Code

## Technische Grundlagen und Funktionsweise

Claude Code ist ein Agent-Host für Entwicklungsaufgaben. Ein Modell entscheidet anhand von Anweisungen, Kontext und Werkzeugdefinitionen über nächste Schritte; der Host verwaltet Dateizugriffe, Ausführung und Interaktion. Projektregeln, Skills und Hooks gehören zu unterschiedlichen Ebenen: Kontext, wiederverwendbares Wissen und Laufzeitereignisse.

## Durchgerechnetes oder praktisches Beispiel

Analysiere ein kleines Repository zunächst nur lesend. Lass den Agenten relevante Dateien, Testbefehle und Risiken nennen. Prüfe anschließend den Diff einer freigegebenen Änderung und führe Tests unabhängig aus.

## Architekturentscheidungen, Grenzen und Risiken

Die Fähigkeit, Shell-Befehle vorzuschlagen, bedeutet keine Berechtigung, sie auszuführen. Konkrete Optionen und Konfigurationspfade sind versionsabhängig; prüfe die Herstellerdokumentation.

## Technische Vertiefung

### Agent-Host statt bloßer Chat-Oberfläche

Die wesentliche Funktion eines Coding-Hosts besteht darin, zwischen Modell und Arbeitsumgebung zu vermitteln. Der Host entdeckt Projektanweisungen, konstruiert Nachrichten, stellt Werkzeuge zur Verfügung und interpretiert Modellantworten. Fordert das Modell einen Dateizugriff an, prüft der Host Berechtigungen und liefert entweder den Inhalt oder einen Fehler zurück. Nach dem Tool-Ergebnis beginnt eine neue Inferenz. Das Modell erhält damit keinen direkten Zugriff auf das Dateisystem; Zugriff entsteht erst durch den ausführenden Host. Ein Agent mit identischem Modell, aber anderer Tool-Auswahl kann deshalb deutlich andere Ergebnisse produzieren.

```mermaid
sequenceDiagram
 participant U as Benutzer
 participant H as Host
 participant M as Modell
 participant F as Dateisystem
 U->>H: Analyseauftrag
 H->>M: Kontext und erlaubte Tools
 M-->>H: Lesevorschlag
 H->>H: Berechtigung prüfen
 H->>F: Lesender Zugriff
 F-->>H: Dateiauszug
 H->>M: Tool-Ergebnis
 M-->>H: Analyse mit Fundstellen
 H-->>U: Ergebnis
```

### Arbeitsweise und Abnahme

Bei einer geplanten Änderung sollte der Benutzer zwischen Analyse, Umsetzung und Integration unterscheiden. Der Agent kann in einer isolierten Arbeitskopie schreiben und Tests ausführen, ohne dass Änderungen in den Hauptbranch gelangen. Ein Checkpoint erleichtert die Wiederherstellung bestimmter Dateiänderungen, ersetzt aber weder Backups noch eine Transaktion für externe Seiteneffekte. Beispielsweise ist eine versendete Nachricht durch das Zurücksetzen einer Datei nicht rückgängig zu machen. Claude Code dokumentiert Checkpoints und Permission-Mechanismen als getrennte Konzepte. Überprüfe die tatsächlich wirksame Konfiguration und den Modus, bevor ein Agent Zugriff auf weitere Werkzeuge erhält.

**Prüfexperiment:** Lege ein Testrepository mit einer absichtlich fehlerhaften Funktion und einem isolierten Test an. Erlaube zunächst nur Lesen. Vergleiche die gefundenen Dateien mit dem Soll. Erteile danach eine eng begrenzte Schreibfreigabe für die Arbeitskopie. Kontrolliere alle Änderungen und den Exitcode des Tests. Quelle: [Claude Code – How it works](https://code.claude.com/docs/en/how-claude-code-works).

## Technische Diagnose und Entscheidung

**Diagnose: Der Agent fordert unerwartet weitreichende Zugriffe an.** Prüfe den tatsächlichen Auftragsumfang, die aktuell geladenen Projektregeln und den Freigabemodus. Ein Tool-Aufruf kann sinnvoll sein, obwohl er für diesen Auftrag noch nicht erlaubt ist. Der Benutzer sollte den konkreten Bedarf beurteilen können, statt eine globale Erlaubnis zu erteilen. Für eine Analyse genügen häufig Dateisuche und gezielte Lesezugriffe. Wenn ein Build notwendig ist, muss dessen Ausführung als eigener Schritt betrachtet werden, weil Buildskripte beliebigen Projektcode ausführen können. Teste die Regeln in einer isolierten Arbeitskopie mit künstlichen Ressourcen. Ein Checkpoint schützt nicht vor allen Seiteneffekten eines Buildprozesses. Quelle für die Host-spezifischen Mechanismen bleibt die installierte Version der Claude-Code-Dokumentation.

## Verständnisfrage mit Musterlösung

Warum genügt ein Prompt mit 'niemals löschen' nicht? Lösung: nur eine außerhalb des Modells durchgesetzte Richtlinie kann Löschoperationen zuverlässig blockieren.

## Vertiefungsaufgabe

Beginne in einem Wegwerf-Repository; prüfe die erlaubten Tools und lasse zunächst nur einen Architekturbericht erzeugen.

[Kapitelübersicht und Quellen](README.md)
