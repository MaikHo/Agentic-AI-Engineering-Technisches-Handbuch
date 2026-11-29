# 9.2 Architekturplanung

## Technische Grundlagen und Funktionsweise

Architekturplanung trennt Verantwortlichkeiten und Abhängigkeiten. Ports-and-Adapters hält Fachlogik unabhängig von HTTP, Datenbank und Modellprovider. Architekturentscheidungen dokumentieren Kontext, Alternativen und Konsequenzen statt nur ein Diagramm.

## Durchgerechnetes oder praktisches Beispiel

Ein `IAgentModel`-Port wird durch einen HTTP-Adapter umgesetzt; ein Fake liefert im Test feste Tool-Calls. Die Domäne kennt keine URL und keinen API-Key.

## Architekturentscheidungen, Grenzen und Risiken

Zu viele Abstraktionen erhöhen Komplexität. Eine Schnittstelle lohnt sich besonders an volatilen oder schwer testbaren Grenzen.

## Technische Vertiefung

### Architekturgrenzen und Dependency Rule

Architekturplanung entscheidet, welche Komponenten verantwortlich sind und in welche Richtung Abhängigkeiten verlaufen. In einer Clean Architecture enthält der Anwendungskern Fachregeln und Schnittstellen, während Infrastrukturadapter beispielsweise HTTP, Datenbank oder Modellprovider implementieren. Der Kern sollte nicht von einem konkreten SDK abhängig sein, wenn dieses austauschbar bleiben soll. Eine solche Trennung ist bei Agentensystemen nützlich, weil Modell-APIs, Tool-Schemata und Laufzeitumgebungen vergleichsweise häufig wechseln.

```mermaid
flowchart LR
 UI[UI oder CLI] --> A[Anwendungsfälle]
 A --> D[Domänenregeln]
 A --> P[Ports]
 I[Provider- und DB-Adapter] --> P
```

Das Dependency-Inversion-Prinzip bedeutet, dass die Infrastruktur die vom Kern benötigten Verträge implementiert. Ein `IModelClient` kann etwa einen neutralen Request entgegennehmen. Ein `IToolPolicy` prüft einen Handlungsvorschlag. Die konkrete Registrierung geschieht am Composition Root, beispielsweise über Dependency Injection. Dadurch kann ein Test einen Fake-Provider verwenden, ohne das gesamte System zu starten. Nicht jede Klasse benötigt allerdings ein Interface; abstrahiere insbesondere echte Austauschgrenzen, Seiteneffekte und Verantwortlichkeiten.

### Architekturentscheidungen festhalten

Ein ADR (Architecture Decision Record) dokumentiert Kontext, Optionen, Entscheidung und Konsequenzen. Für einen Agenten-Host könnte die Entscheidung lauten, Task-Zustand relational zu speichern und semantische Notizen separat zu indexieren. Alternativen sind ein reiner Dateispeicher oder ein ausschließlich vektorbasierter Speicher. Die Entscheidung muss begründen, welche Anforderungen durch Transaktionen, Suche, Wartbarkeit und Fehlerwiederherstellung erfüllt werden. Ein Agent sollte vorhandene ADRs berücksichtigen und Architekturabweichungen ausdrücklich als Vorschlag kennzeichnen. Zu viel Abstraktion erzeugt unnötige Komplexität; überprüfe, welche Grenzen tatsächlich unabhängig getestet oder ausgetauscht werden müssen.

## Technische Diagnose und Entscheidung

**Diagnose: Ein Providerwechsel erfordert Änderungen in vielen Fachklassen.** Suche direkte Abhängigkeiten von externen Request- und Response-Typen im Anwendungskern. Wenn jede Komponente die Besonderheiten eines Providers kennen muss, ist die Adaptergrenze zu schwach. Definiere ein internes Modell für die tatsächlich benötigten Fähigkeiten und übersetze an einer Stelle. Achte darauf, providerabhängige Informationen nicht unnötig zu verwerfen, beispielsweise Abschlussgründe oder Nutzungsdaten. Eine übermäßig allgemeine Schnittstelle mit beliebigen Dictionaries kann ebenfalls schlecht testbar sein. Beginne mit einem kleinen, typisierten Vertrag und erweitere ihn bei konkretem Bedarf. Führe einen Konformitätstest mit zwei Fake-Adaptern durch. Die Fachlogik muss dieselben akzeptierten und abgelehnten Zustände erzeugen, auch wenn die externen Schnittstellen unterschiedlich serialisieren.

## Verständnisfrage mit Musterlösung

Wo gehört ein HTTP-Statuscode hin? Lösung: in den Adapter bzw. seine Fehlerübersetzung, nicht in die Fachdomäne.

## Vertiefungsaufgabe

Erstelle einen ADR mit zwei Alternativen, Konsequenzen und einem Kriterium zur späteren Neubewertung.

[Kapitelübersicht und Quellen](README.md)
