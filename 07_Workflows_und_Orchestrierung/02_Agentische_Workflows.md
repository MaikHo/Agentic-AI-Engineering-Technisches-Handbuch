# 7.2 Agentische Workflows

## Technische Grundlagen und Funktionsweise

Agentische Workflows überlassen ausgewählte Entscheidungen über Schritte einem Modell. Der Host kann feste Phasen mit flexibler Werkzeugwahl kombinieren. Die Grenze zwischen erlaubter Flexibilität und deterministischen Invarianten ist eine zentrale Architekturentscheidung.

## Durchgerechnetes oder praktisches Beispiel

Ein Rechercheworkflow erlaubt maximal drei Suchanfragen und verlangt Quellen für jede Aussage. Die Reihenfolge der Suchbegriffe darf das Modell bestimmen, die Ausgabekriterien nicht.

## Architekturentscheidungen, Grenzen und Risiken

Flexible Planung verbessert offene Aufgaben, verschlechtert aber Vorhersagbarkeit und Kostenkontrolle.

## Technische Vertiefung

### Dynamische Planung unter festen Grenzen

Ein agentischer Workflow lässt das Modell bestimmte nächste Schritte auswählen. Das ist sinnvoll, wenn die nötigen Informationen und Handlungsschritte nicht im Voraus vollständig feststehen. Bei einer Fehleranalyse kann das Modell entscheiden, ob zunächst Logs, Quellcode oder Konfiguration untersucht werden. Der Host bleibt dennoch für Zustandsübergänge, Berechtigungen und Budgets verantwortlich. Dynamik im Suchpfad bedeutet nicht, dass auch Sicherheitsregeln dynamisch vom Modell verändert werden dürfen.

Eine praktikable Hybridarchitektur verwendet eine deterministische äußere Schleife und einen modellgestützten inneren Entscheidungsschritt. Der äußere Workflow legt beispielsweise fest: Analyse, Änderungsvorschlag, Freigabe, Umsetzung, Validierung. Innerhalb der Analyse darf der Agent eine begrenzte Auswahl lesender Werkzeuge einsetzen. Dadurch wird explorative Arbeit möglich, ohne dass ein Modell eigenständig den Prozess zur produktiven Integration umgehen kann.

### Wahl des Verfahrens

Wenn alle Schritte und Eingaben bekannt sind, ist ein gewöhnlicher Workflow oft günstiger und einfacher zu testen. Wenn unbekannte Abhängigkeiten untersucht werden müssen, kann eine agentische Phase hilfreich sein. Eine Kombination ist bei komplexen Aufgaben häufig sinnvoller als maximale Autonomie. Ein Beispiel ist ein Supportsystem: Kategorien mit eindeutigem Verfahren werden direkt verarbeitet, unklare Fälle erhalten eine agentische Recherche, die endgültige Aktion bleibt an einen festen Freigabepfad gebunden.

Miss die Verbesserung gegenüber einer deterministischen Baseline. Erhebe Erfolgsrate, notwendige menschliche Eingriffe, Laufzeit, Tokens und unerlaubte Aktionsversuche. Ein flexibler Agent, der dieselbe Aufgabe mit höherem Aufwand und mehr Fehlern löst, ist keine Verbesserung. Quelle: [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents).

## Technische Diagnose und Entscheidung

**Diagnose: Ein Agentenworkflow wählt immer komplexere Recherchepfade.** Prüfe die Definition des Erfolgs und die verfügbare Evidenz. Wenn „möglichst gründlich“ das einzige Ziel ist, existiert kein natürlicher Endpunkt. Definiere stattdessen eine Menge benötigter Belege oder konkrete Akzeptanztests. Der Host sollte verhindern, dass der Agent immer neue Werkzeuge oder Suchbereiche hinzufügt, ohne dass diese dem ursprünglichen Ziel dienen. Eine feste äußere Pipeline kann eine maximale Anzahl explorativer Schritte zulassen und bei unzureichender Evidenz zur menschlichen Klärung wechseln. Vergleiche mit einem einfachen Suchworkflow, der dieselben Quellen nutzt. Wenn die agentische Variante mehr Aufwand erzeugt, aber keine zusätzlichen relevanten Belege liefert, ist der dynamische Kontrollfluss für diese Aufgabe nicht gerechtfertigt.

## Verständnisfrage mit Musterlösung

Wann ist ein fester Workflow vorzuziehen? Lösung: bei stabilen Regeln, klaren Eingaben und bekannten Übergängen.

## Vertiefungsaufgabe

Vergleiche einen festen Suchablauf mit dynamischer Toolauswahl und miss Ergebnisqualität sowie Aufrufzahl.

[Kapitelübersicht und Quellen](README.md)
