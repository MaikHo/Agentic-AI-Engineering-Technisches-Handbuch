# 5.4 Hooks

## Technische Grundlagen und Funktionsweise

Hooks reagieren auf Laufzeitereignisse, etwa vor einer Werkzeugausführung oder nach einer Änderung. Sie können Beobachtung, Validierung oder deterministische Richtlinien implementieren, sofern der Host entsprechende Garantien bietet.

## Durchgerechnetes oder praktisches Beispiel

Ein Pre-Tool-Hook prüft einen Zielpfad gegen erlaubte Verzeichnisse; ein Post-Tool-Hook erfasst Exitcode und Laufzeit. Ein Test simuliert erlaubte und blockierte Aktionen.

## Architekturentscheidungen, Grenzen und Risiken

Nicht jeder Hook ist fail-closed. Ein optionaler Logging-Hook ist kein Ersatz für die zentrale Autorisierung.

## Technische Vertiefung

### Hooks als Lebenszyklus-Erweiterung

Ein Hook reagiert auf ein bestimmtes Laufzeitereignis, beispielsweise vor einem Tool-Aufruf, nach der Ausführung oder beim Abschluss einer Sitzung. Im Unterschied zu einem Skill muss er nicht erst vom Modell ausgewählt werden. Je nach Host kann ein Hook einen Prozess ausführen, Metadaten liefern oder eine Aktion blockieren. Welche Ereignisse existieren und ob eine Rückgabe tatsächlich blockierend wirkt, ist Teil des konkreten Host-Vertrags.

```mermaid
sequenceDiagram
 participant H as Host
 participant B as Pre-Tool-Hook
 participant T as Tool
 participant A as Post-Tool-Hook
 H->>B: Aufruf und Metadaten
 B-->>H: Entscheidung
 alt erlaubt
 H->>T: Ausführen
 T-->>H: Ergebnis
 H->>A: Status und Laufzeit
 A-->>H: Zusatzprüfung
 else blockiert
 H->>H: Fehler protokollieren
 end
```

Ein Pre-Tool-Hook kann etwa prüfen, ob ein Pfad in einem erlaubten Verzeichnis liegt. Ein Post-Tool-Hook kann Testergebnisse strukturieren oder eine Metrik erfassen. Eine Sicherheitsprüfung darf jedoch nicht ausschließlich auf einem Hook beruhen, wenn dieser durch andere Konfigurationen deaktiviert oder umgangen werden kann. Die unterliegende Dateisystem- und Identitätsgrenze muss bestehen bleiben.

Hooks benötigen Timeouts und klare Fehlersemantik. Fällt ein optionaler Telemetrie-Hook aus, kann der Auftrag möglicherweise fortgesetzt werden. Fällt eine obligatorische Sicherheitsprüfung aus, sollte die riskante Operation blockiert bleiben. Vermeide rekursive Hook-Ausführung und langlaufende Prozesse im interaktiven Pfad. Teste einen erfolgreichen Aufruf, eine Ablehnung und einen Hook-Timeout separat. Prüfe außerdem, dass Logs keine Secrets oder unkontrolliert große Tool-Ausgaben enthalten.

## Technische Diagnose und Entscheidung

**Diagnose: Ein Hook macht sämtliche Tool-Aufrufe langsam.** Miss die Laufzeit des Hooks getrennt von der eigentlichen Operation. Ein Pre-Tool-Hook, der bei jedem lesenden Zugriff einen großen Index neu erstellt, kann den Nutzen der Agentenarchitektur zunichtemachen. Prüfe, welche Informationen statisch sind und sicher zwischengespeichert werden dürfen. Eine Cache-Invalidierung muss Änderungen an Berechtigungen und Konfiguration berücksichtigen. Sicherheitskritische Prüfungen dürfen bei Timeout nicht unbemerkt übersprungen werden. Optionale Diagnosehooks können dagegen je nach Anforderung mit einem dokumentierten Fehler fortfahren. Vermeide, dass ein Hook durch eigene Tool-Aufrufe rekursiv denselben Hook auslöst. Teste parallele Ausführungen, um Konflikte in gemeinsam verwendeten Logdateien oder temporären Verzeichnissen zu erkennen. Hook-Laufzeit ist Teil der Gesamtlatenz eines Agenten.

## Verständnisfrage mit Musterlösung

Was passiert, wenn der Policy-Hook abstürzt? Lösung: sicherheitskritische Aktionen müssen standardmäßig blockiert werden.

## Vertiefungsaufgabe

Ein Pre-Tool-Guard prüft Toolname und Argumente; bei fehlender Policy wird verweigert, nicht freigegeben.

[Kapitelübersicht und Quellen](README.md)
