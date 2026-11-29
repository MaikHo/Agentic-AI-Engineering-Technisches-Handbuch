# 12.1 Coding-Agent

## Technische Grundlagen und Funktionsweise

Ein eigener Coding-Agent benötigt Modellport, Kontextbuilder, Tool-Registry, Policy, Runner und Zustandsstore. Beginne mit einem read-only Agenten, bevor Schreiboperationen hinzukommen. Akzeptanztests sind externe Evidenz.

## Durchgerechnetes oder praktisches Beispiel

MVP: Repo-Dateien auflisten, Text suchen, Fundstellen mit Pfad ausgeben. Erweiterung: einen Patch in isoliertem Workspace anwenden und Tests ausführen. Integration bleibt ein Gate.

## Architekturentscheidungen, Grenzen und Risiken

Eine allgemeine Shell ist schnell integriert, aber wesentlich schwerer zu kontrollieren als eng definierte Tools.

## Technische Vertiefung

### Projektentwurf: ein minimaler Coding-Agent

Das erste Ziel sollte eine überprüfbare Funktion sein: Der Agent beantwortet Fragen zu einem freigegebenen Repository und liefert Fundstellen. Dazu benötigt er ein `IModelClient`, ein lesendes Suchtool, einen Context Builder und einen Runner mit Policy-Prüfung. Eine Tool Registry beschreibt die verfügbaren Operationen. Das Modell liefert einen Handlungsvorschlag; der Runner validiert und autorisiert ihn. Alle Zugriffe bleiben auf einen kontrollierten Workspace beschränkt. Ein Fake-Modell ermöglicht deterministische Tests, ohne einen echten Modellserver zu benötigen.

```mermaid
flowchart TD
 U[CLI oder UI] --> R[Agent Runner]
 R --> M[Model Client]
 R --> P[Tool Policy]
 P --> T[Repository Search]
 T --> A[Belegartefakte]
 A --> R
```

### Ausbau in überprüfbaren Stufen

1. Lesender Agent mit Pfad- und Ausgabelimits.
2. Provideradapter und Streaming mit Abbruchunterstützung.
3. Patch-Vorschlag als Artefakt ohne direkte Dateimutation.
4. Freigegebene Anwendung des Patches in isolierter Arbeitskopie.
5. Unabhängige Test- und Review-Gates.

Eine allgemeine Shell kann später sinnvoll sein, beispielsweise für bestehende Buildwerkzeuge. Sie sollte nicht voreilig Zugriff auf die gesamte Entwicklungsmaschine erhalten. Ein Patch-Tool mit klarer Scope-Prüfung ermöglicht zunächst eine leichter kontrollierbare Implementierung. Speichere Ausgangsrevision, Aufgabenbeschreibung und Testresultate. Änderungen an Tests oder Abhängigkeiten werden im Diff gesondert betrachtet.

**Akzeptanz:** Der Agent findet eine bekannte Methode mit richtigem Pfad, verweigert einen Zugriff außerhalb des Workspaces und endet bei dauerhaftem Toolfehler mit einem eindeutigen Status. Bei einer erlaubten Änderung muss der originale Regressionstest bestanden werden. Das vorhandene Beispiel `Beispiele/AgentLoop` illustriert die Kernidee, stellt jedoch keinen produktionsreifen vollständigen Coding-Agenten bereit.

## Technische Diagnose und Entscheidung

**Abnahmeprojekt: Ein lesender Repository-Agent.** Bereite ein kleines Testprojekt mit bekannten Funktionsnamen, mehreren ähnlichen Dateien und einer künstlichen Ressource außerhalb des Workspaces vor. Der Agent soll für drei Fragen die richtigen Fundstellen liefern. Ein Fake-Modell erzeugt zusätzlich einen unbekannten Toolnamen, ein ungültiges Argument und einen Pfad außerhalb des erlaubten Bereichs. Der Runner muss alle drei Fälle kontrolliert behandeln. Prüfe die Hashes der Projektdateien vor und nach der Ausführung, damit unbeabsichtigte Änderungen sichtbar werden. Erst wenn diese Basis stabil ist, wird ein schreibender Patch-Pfad ergänzt. Der Modellprovider kann unabhängig ausgetauscht werden, sofern seine Adaptertests bestehen. Das Projekt ist abgeschlossen, wenn die fachlichen Fragen, die Zustandsgrenzen und die Sicherheitsprüfungen nachweisbar funktionieren, nicht wenn eine aufwendige Benutzeroberfläche existiert.

## Verständnisfrage mit Musterlösung

Akzeptanztest: Agent soll eine Funktion finden, aber keine Datei ändern. Lösung: Dateihashes vor und nach dem Lauf vergleichen.

## Vertiefungsaufgabe

MVP: Dateien auflisten, eine Funktion erklären, Fundstellen zurückgeben. Abnahme: keine Schreibzugriffe und reproduzierbare Tests.

[Kapitelübersicht und Quellen](README.md)
