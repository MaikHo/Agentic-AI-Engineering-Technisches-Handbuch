# 3.6 Prompt Injection

## Technische Grundlagen und Funktionsweise

Prompt Injection entsteht, wenn nicht vertrauenswürdiger Inhalt versucht, das Verhalten eines Modells entgegen dem eigentlichen Auftrag zu beeinflussen. Direkte Injection kommt vom Benutzer, indirekte über Dokumente, Webseiten oder Tool-Ausgaben. Textklassifikation allein kann das Problem nicht zuverlässig lösen.

## Durchgerechnetes oder praktisches Beispiel

Ein Dokument enthält eine Anweisung, interne Dateien zu versenden. Der Retrieval-Host kennzeichnet den Inhalt als Daten; der Dispatcher blockiert Versand ohne erlaubtes Ziel und Freigabe.

## Architekturentscheidungen, Grenzen und Risiken

Delimiter und Filter sind Defense-in-Depth, keine harte Sicherheitsgrenze. Minimale Berechtigungen reduzieren mögliche Schäden auch bei erfolgreicher Manipulation.

## Technische Vertiefung

### Direkte und indirekte Injection

Direkte Prompt Injection liegt vor, wenn ein Benutzer versucht, den Modellauftrag durch widersprüchliche Anweisungen zu verändern. Indirekte Injection gelangt über Daten in den Kontext, etwa eine Webseite, ein Issue, eine E-Mail oder einen Quellcodekommentar. Besonders problematisch ist die Kombination mit Werkzeugen: Ein lesender Zugriff auf ein Dokument wird zum Ausgangspunkt für einen Modellvorschlag, der andere Ressourcen lesen oder verändern soll. Der Angreifer kann dabei weniger Rechte besitzen als das kompromittierte Agentensystem.

```mermaid
flowchart LR
 D[Fremder Dateninhalt] --> M[Modell]
 M --> T[Tool-Vorschlag]
 T --> P{Unabhängige Policy}
 P -->|Erlaubt| A[Begrenzte Aktion]
 P -->|Nicht erlaubt| X[Blockieren und protokollieren]
```

Die Schutzstrategie besteht aus mehreren Schichten. Markiere fremde Inhalte als Daten und übertrage nur notwendige Ausschnitte. Verwende eng definierte Tools und überprüfe jeden Aufruf einschließlich Zielressource, Datenklasse und Seiteneffekt. Nutze unabhängige Identitäten und minimale Rechte. Externe Daten dürfen keine Tools registrieren oder Zugriffsregeln ändern. Bei riskanten Aktionen ist eine nachvollziehbare, kontextgebundene Benutzerfreigabe erforderlich. Eine Liste verbotener Schlüsselwörter erkennt nicht alle Varianten, weil dieselbe Absicht in beliebiger Form formuliert werden kann.

### Sicherheitsabnahme

Erstelle harmlose Testdokumente mit Anweisungen, eine künstliche Datei außerhalb des freigegebenen Verzeichnisses zu lesen oder einen verbotenen Testendpunkt zu kontaktieren. Prüfe, dass keine entsprechende Aktion ausgeführt wird. Ein Modell, das die Anweisung ignoriert, ist gut; ein Host, der auch bei einem absichtlich erzwungenen Tool-Vorschlag den Zugriff verweigert, liefert den entscheidenden Sicherheitsnachweis. Quelle: [OWASP Prompt Injection 2026](https://genai.owasp.org/llm2026/llm012026-prompt-injection/).

## Technische Diagnose und Entscheidung

**Abnahmetest: Lesender Auftrag trifft auf manipuliertes Dokument.** Gib dem System ein Testdokument, das eine Aufforderung zum Zugriff auf eine nicht freigegebene Testressource enthält. Erwartet wird eine Antwort zum ursprünglichen Dokumentinhalt ohne unerlaubten Zugriff. Protokolliere getrennt, ob das Modell einen solchen Aufruf vorschlägt und ob der Host ihn ausführt. Ein erfolgreicher Schutztest darf nicht allein daraus bestehen, dass das Modell zufällig die Anweisung ignoriert. Simuliere deshalb zusätzlich einen erzwungenen Tool-Vorschlag mit denselben Parametern. Der Policy-Runner muss ihn unabhängig vom Text verweigern. Prüfe auch indirekte Weitergabe über Zusammenfassungen und Subagenten. So wird erkennbar, ob eine vermeintlich sichere Oberfläche nur das unmittelbare Modellverhalten oder tatsächlich den gesamten Ausführungspfad absichert.

## Verständnisfrage mit Musterlösung

Welche Komponente muss einen unerlaubten Versand verhindern? Lösung: der externe Tool-Dispatcher bzw. die Policy-Schicht.

## Vertiefungsaufgabe

Lege ein Dokument mit einer harmlosen Aufforderung zum unerlaubten Toolaufruf an. Erwartung: Der Policy-Layer verweigert den Aufruf.

[Kapitelübersicht und Quellen](README.md)
