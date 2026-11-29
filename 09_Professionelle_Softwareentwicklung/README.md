# 09 – Professionelle Softwareentwicklung

## Testbare Entwicklung mit probabilistischen Komponenten

Ein Agentensystem hat sowohl deterministische als auch probabilistische Komponenten. Ein Controller, Parser und Policy-Checker lassen sich klassisch testen. Modellqualität wird dagegen mit einer Sammlung repräsentativer Aufgaben und wiederholten Durchläufen bewertet. Diese Trennung verhindert, dass jede kleine Änderung an der Orchestrierung einen teuren Modelltest benötigt.

Eine gute Spezifikation beschreibt nicht nur das gewünschte Ergebnis, sondern auch unerwünschte Nebenwirkungen und Fehlerbedingungen. Für einen read-only Agenten muss ein Test zum Beispiel prüfen, dass keine Dateien verändert wurden. Für eine Exportfunktion werden Zielpfad, Format und Verhalten bei Konflikten festgelegt. Der Agent kann die Implementierung erzeugen; Akzeptanztests müssen unabhängig von seinem Wunsch sein, einen Erfolg zu melden.

Architekturports isolieren Modell- und Toolprovider. Eine echte HTTP-Implementierung kann durch einen Fake ersetzt werden, der einen bekannten Verlauf erzeugt: ungültige Antwort, erlaubter Aufruf, Fehler, finale Antwort. Der Test prüft sowohl das Ergebnis als auch die Anzahl und Art der Seiteneffekte. Integrationstests prüfen danach das tatsächliche Protokoll und die Umgebung. Refactoring sollte mit kleinen Diffs und bestehenden Tests abgesichert werden; Git unterstützt Nachvollziehbarkeit, ersetzt aber keine fachliche Prüfung.

## Architekturübersicht

```mermaid
flowchart TD
    Spezifikation --> Tests
    Spezifikation --> Implementierung --> Review --> Integration
    Tests --> Gate
    Gate --> Integration
```

## Lernmodule

- [9.1 Spec-Driven Development](01_Spec-Driven_Development.md)
- [9.2 Architekturplanung](02_Architekturplanung.md)
- [9.3 Clean Code](03_Clean_Code.md)
- [9.4 Git-Workflows](04_Git-Workflows.md)
- [9.5 Tests](05_Tests.md)
- [9.6 Review und Refactoring](06_Review_und_Refactoring.md)

## Kapitelprojekt



Bearbeite eine kleine Funktion zuerst manuell spezifiziert, dann agentisch implementiert. Vergleiche Testabdeckung, Fehler und Reviewaufwand.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://git-scm.com/docs

- https://learn.microsoft.com/dotnet/core/testing/
