# 7.3 Software Factories

## Technische Grundlagen und Funktionsweise

Eine Software Factory bezeichnet hier eine Architektur für wiederholbare Softwarelieferung, nicht einen standardisierten Agententyp. Sie verbindet Task-Spezifikationen, isolierte Ausführung, Build/Test-Gates, Artefakte und nachvollziehbare Freigaben. Agenten sind austauschbare Worker.

## Durchgerechnetes oder praktisches Beispiel

Eine Task wird geplant, einem Workspace zugeordnet, implementiert, getestet und überprüft. Nur ein bestandener Gate-Status erlaubt Integration. Fehlgeschlagene Tasks werden mit Befunden zurückgestellt.

## Architekturentscheidungen, Grenzen und Risiken

Mehr Infrastruktur lohnt sich bei wiederholten Aufgaben und Parallelität; bei kleinen Änderungen ist ein einfacher Agent Loop günstiger.

## Technische Vertiefung

### Software Factory als organisatorisch-technisches Konzept

Der Begriff Software Factory ist nicht einheitlich normiert. In diesem Handbuch bezeichnet er ein System, das Entwicklungsaufträge über wiederverwendbare, versionierte Prozesse in überprüfbare Artefakte überführt. Ein Agent Loop kann Bestandteil einer Factory sein, ersetzt aber nicht Aufgabenverwaltung, Artefaktversionierung, Qualitätsgates und Integration. Die Factory legt nicht zwingend jedes Detail eines Implementierungswegs fest; sie legt die Bedingungen fest, unter denen Arbeit als akzeptiert gilt.

```mermaid
flowchart LR
 S[Versionierte Spezifikation] --> Q[Task Store]
 Q --> W[Worker und Agenten]
 W --> A[Patch und Testartefakte]
 A --> G{Qualitätsgates}
 G -->|Bestanden| I[Integration]
 G -->|Nicht bestanden| Q
```

Eine Factory braucht eine dauerhafte Beziehung zwischen Anforderung, Task, Arbeitsbranch, Testresultat und ausgelieferter Version. Diese Traceability ermöglicht spätere Fehleranalysen. Ein Modell darf eine nicht erfüllte Akzeptanzbedingung nicht durch eine aktualisierte Erfolgsmeldung ersetzen. Bei mehreren Teams oder parallelen Aufträgen muss die Factory Abhängigkeiten und Integrationskonflikte berücksichtigen.

### Minimale Umsetzung

Starte mit einem Task-Store, einem Worker, einer isolierten Arbeitskopie und einem unabhängigen Test-Gate. Ergänze einen Scheduler erst, wenn tatsächlich mehrere Aufgaben koordiniert werden müssen. Eine anspruchsvolle Oberfläche, zahlreiche spezialisierte Agenten und ein umfangreicher eigener Frameworkcode sind keine Voraussetzungen für einen funktionierenden Produktionsprozess. Umgekehrt ist ein lang laufender Coding-Agent ohne persistente Aufträge und unabhängige Abnahme noch keine vollständige Factory. Vergleiche die Anzahl akzeptierter Änderungen pro Zeit und die Nacharbeitsquote mit einem konventionellen Entwicklungsprozess.

## Technische Diagnose und Entscheidung

**Abnahmetest: Eine Factory meldet einen Task als fertig.** Prüfe, ob Spezifikation, Task-ID, Ausgangscommit, Patch und Testergebnis miteinander verknüpft sind. Ein Abschluss ohne diese Referenzen ist möglicherweise nur eine Modellbehauptung. Der Integrationsprozess sollte den Artefaktstatus unabhängig auswerten. Wenn ein Test fehlgeschlagen ist, bleibt der Task offen oder erhält einen Fehlerstatus; eine textuelle Zusammenfassung kann diesen Status nicht verändern. Simuliere außerdem eine Änderung des Zielbranches während der Bearbeitung. Die Factory muss vor der Integration erneut prüfen, ob die Änderung kompatibel ist. Eine Nacharbeitsquote und die Zeit von freigegebener Aufgabe bis akzeptierter Integration sind geeignete Leistungskennzahlen. Die Anzahl gleichzeitig aktiver Agenten ist dagegen nur eine Ressourcenkennzahl, keine Garantie für produktiven Fortschritt.

## Verständnisfrage mit Musterlösung

Was unterscheidet die Factory vom Loop? Lösung: persistenter Auftrags- und Artefakt-Lifecycle mit externen Qualitätsgates.

## Vertiefungsaufgabe

Definiere Artefakte, Verantwortlichkeiten und Gates einer kleinen Factory; vermeide reine Agentenrollen ohne Prüfmechanismus.

[Kapitelübersicht und Quellen](README.md)
