# 4.1 Agentenarchitektur

## Technische Grundlagen und Funktionsweise

Agenten kombinieren ein Modell mit einem Host, externem Zustand und Werkzeugen. Ein Modellaufruf ist eine Funktion der Eingabe; agentisches Verhalten entsteht aus der wiederholten Auswahl von Aktionen und der Rückführung ihrer Ergebnisse. Der Host kontrolliert die Ausführung.

## Durchgerechnetes oder praktisches Beispiel

Ein Rechercheagent wählt Suche, liest einen Treffer und bewertet, ob eine weitere Suche nötig ist. Ein eigener Controller speichert jede Aktion samt Ergebnisreferenz.

## Architekturentscheidungen, Grenzen und Risiken

Ein Agent ohne Werkzeuge kann nur Texte erzeugen; mehr Werkzeuge erhöhen Handlungsmöglichkeiten und Angriffsfläche.

## Technische Vertiefung

### Komponenten und Verantwortlichkeiten

Ein LLM wird erst durch die umgebende Laufzeit zu einem handlungsfähigen Agenten. Das Modell liefert eine Interpretation oder einen Handlungsvorschlag. Der Harness verwaltet hingegen die Sitzung, wählt den tatsächlich bereitgestellten Kontext, prüft Argumente und führt erlaubte Werkzeuge aus. Der Task-Store hält den dauerhaften Arbeitszustand. Ein Validator überprüft fachliche Akzeptanzbedingungen. Diese Komponenten haben unterschiedliche Vertrauensniveaus: Ein Modelloutput ist ein Vorschlag, während ein vom Testprozess gelieferter Exitcode ein beobachtetes technisches Ereignis darstellt. Auch dieses Ereignis muss in seinem Kontext interpretiert werden, beispielsweise wenn Tests übersprungen wurden.

```mermaid
flowchart TD
 U[Ziel] --> H[Agent Harness]
 H --> C[Context Builder] --> M[Modell]
 M --> H
 H --> P[Policy] --> T[Tool Runner]
 T --> S[State Store] --> H
 H --> V[Validator]
 V -->|bestanden| R[Ergebnis]
 V -->|offen und Budget vorhanden| H
```

Ein modularer Agent lässt sich mit einem Fake-Modell testen, das vorgegebene Tool-Calls erzeugt. Damit können Fehler wie unbekannte Werkzeuge, ungültige Argumente und auslaufende Budgets unabhängig von einem echten Modell reproduziert werden. Ein Framework ist sinnvoll, wenn es bestehende Funktionen für Modelladapter, Toolregistrierung, Tracing und Zustände bereitstellt. Eine Eigenimplementierung bietet dagegen Kontrolle über spezielle Zustands- und Sicherheitsanforderungen, erhöht aber Test- und Wartungsaufwand. Die entscheidende Frage ist nicht, wie viele Agentenklassen existieren, sondern welche Garantien der Host an seinen Systemgrenzen tatsächlich durchsetzt.

Referenz: [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents).

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Framework oder Eigenimplementierung?** Inventarisiere die benötigten Funktionen: Modelladapter, Tools, Streaming, Zustand, Berechtigungen, Telemetrie und Wiederaufnahme. Wenn ein Framework diese Funktionen in einer testbaren Form bereitstellt, kann es erheblichen Implementierungsaufwand sparen. Prüfe aber, ob eigene Policies vor tatsächlichen Seiteneffekten durchsetzbar sind und ob persistente Zustände exportiert werden können. Eine Eigenimplementierung ist besonders dann sinnvoll, wenn spezielle Anforderungen an Scheduling oder Transaktionsgrenzen nicht abgedeckt sind. Beginne mit einem kleinen Prototyp, der einen Fake-Modellaufruf und einen verweigerten Tool-Zugriff demonstriert. Die Auswahl sollte sich an beobachtbaren Eigenschaften, Lizenz, Wartbarkeit und Integrationsaufwand orientieren, nicht an der Anzahl beworbener Agentenfeatures.

## Verständnisfrage mit Musterlösung

Wo liegen Berechtigungen? Lösung: in der Host-Policy, nicht im Sprachmodell.

## Vertiefungsaufgabe

Zeichne die Schnittstellen Modellclient, Toolregistry, Policy, StateStore und Executor getrennt.

[Kapitelübersicht und Quellen](README.md)
