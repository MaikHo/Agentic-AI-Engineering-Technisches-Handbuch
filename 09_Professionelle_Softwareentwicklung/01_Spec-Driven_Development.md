# 9.1 Spec-Driven Development

## Technische Grundlagen und Funktionsweise

Spec-Driven Development verwendet eine überprüfbare Spezifikation als Grundlage der Implementierung. Sie enthält fachliche Ziele, Grenzen, Schnittstellen, Fehlerfälle und Akzeptanzkriterien. Ein Agent kann Spezifikationen vorschlagen, aber fachliche Entscheidungen brauchen die zuständige Autorität.

## Durchgerechnetes oder praktisches Beispiel

Für einen Parser definiere Eingabeformat, Verhalten bei fehlenden Spalten, Zeichencodierung und erwartete Fehlermeldungen. Schreibe Tests aus diesen Kriterien vor der Implementierung.

## Architekturentscheidungen, Grenzen und Risiken

Zu starre Spezifikationen können Änderungen erschweren; unklare Spezifikationen fördern erfundene Anforderungen.

## Technische Vertiefung

### Spezifikation als Vertrag, nicht als Prompt-Sammlung

Spec-Driven Development beginnt mit einem möglichst eindeutigen fachlichen Ziel und überprüfbaren Randbedingungen. Eine Spezifikation beschreibt beobachtbares Verhalten, erlaubte Eingaben, Fehlerfälle, Qualitätsanforderungen und den Geltungsbereich. Sie sollte nicht jede Implementierungsentscheidung vorwegnehmen, sofern diese nicht aus Architektur- oder Sicherheitsgründen verbindlich ist. Dadurch erhalten menschliche Entwickler und Agenten denselben Bezugspunkt. Eine generierte Aufgabenliste ist dagegen ein Plan zur Umsetzung und darf die ursprünglichen Anforderungen nicht stillschweigend verändern.

```mermaid
flowchart LR
 S[Spezifikation] --> T[Akzeptanzkriterien]
 S --> P[Implementierungsplan]
 P --> C[Codeänderung]
 T --> G[Unabhängige Abnahme]
 C --> G
 G --> R[Akzeptiertes Ergebnis]
```

### Beispiel: Eingabevalidierung

Eine API soll eine Mengenangabe zwischen 1 und 100 akzeptieren. Die Spezifikation definiert, wie fehlende, nicht ganzzahlige und außerhalb des Bereichs liegende Werte behandelt werden. Akzeptanztests prüfen Grenzwerte 0, 1, 100 und 101 sowie ungültige Eingaben. Der Agent kann die Implementierung frei wählen, solange der öffentliche Vertrag erhalten bleibt. Wenn der bestehende Vertrag beispielsweise HTTP 400 verlangt, darf der Agent nicht eigenständig 422 als „bessere“ Lösung einführen.

Die Traceability verbindet Anforderung, Task, Test und Commit. Bei einer späteren Änderung lässt sich feststellen, welche Annahme und welcher Test betroffen sind. Das reduziert das Risiko, dass ein Agent technische Entscheidungen aus einer veralteten Zusammenfassung übernimmt. Spezifikationen können selbst widersprüchlich oder unvollständig sein. In diesem Fall ist eine offene Frage oder ein dokumentierter Entscheidungsvorschlag sinnvoller als eine unmarkierte Interpretation. Prüfe die Anforderungen vor der Implementierung auf Testbarkeit, Konflikte und relevante Randfälle.

## Technische Diagnose und Entscheidung

**Diagnose: Die Implementierung besteht alle Tests, widerspricht aber der Anforderung.** Prüfe, ob die Tests tatsächlich aus der bestätigten Spezifikation abgeleitet wurden. Wenn der Agent sowohl Anforderungen als auch Tests und Implementierung gleichzeitig verändert hat, können sie untereinander konsistent, aber fachlich falsch sein. Bewahre die ursprüngliche Akzeptanzbedingung als unabhängige Referenz. Ein Test für eine Obergrenze muss beispielsweise auch den ersten ungültigen Wert oberhalb dieser Grenze prüfen. Fehlende Anforderungen werden als offene Fragen dokumentiert; sie dürfen nicht durch beliebige Modellannahmen ersetzt werden. Ergänze die Traceability, sodass jeder wichtige Test einer Anforderung zugeordnet werden kann. Eine gut strukturierte Spezifikation reduziert Interpretationsaufwand, bleibt aber ein zu prüfendes Dokument und keine automatisch vollständige Wahrheit über das gewünschte System.

## Verständnisfrage mit Musterlösung

Ein gewünschtes Verhalten fehlt in der Spezifikation. Lösung: als offene Entscheidung behandeln statt stillschweigend erfinden.

## Vertiefungsaufgabe

Schreibe Given-When-Then-Fälle für eine Validierung und lasse Grenzfälle vor dem Code identifizieren.

[Kapitelübersicht und Quellen](README.md)
