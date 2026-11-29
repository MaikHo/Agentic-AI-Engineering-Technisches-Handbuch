# 9.5 Tests

## Technische Grundlagen und Funktionsweise

Tests prüfen erwartetes Verhalten anhand unabhängiger Kriterien. Unit-Tests isolieren Logik, Integrationstests prüfen Adapter, End-to-End-Tests den gesamten Ablauf. Modellantworten sind stochastisch; Fake-Modelle erlauben deterministische Controller-Tests.

## Durchgerechnetes oder praktisches Beispiel

Ein Fake gibt zuerst einen unzulässigen Tool-Aufruf, danach eine finale Antwort zurück. Der Test prüft, dass der Dispatcher nicht ausgeführt wurde und der Status korrekt ist.

## Architekturentscheidungen, Grenzen und Risiken

Ein Agent kann Tests an seine fehlerhafte Implementierung anpassen. Akzeptanztests sollten aus unabhängigen Anforderungen stammen.

## Technische Vertiefung

### Testebenen für KI-gestützte Systeme

Unit-Tests prüfen isolierte Geschäftslogik, etwa eine Policy-Entscheidung oder einen Task-Zustandsübergang. Integrationstests überprüfen die Zusammenarbeit mit echten Komponenten, beispielsweise eine Datenbanktransaktion oder einen Modelladapter. End-to-End-Tests untersuchen den vollständigen Ablauf aus Nutzersicht. Bei Agentensystemen kommt eine weitere Testart hinzu: die Evaluation stochastischer Modellentscheidungen auf einem repräsentativen Aufgabensatz. Diese Ebenen ergänzen einander. Ein erfolgreiches Modell-Eval ersetzt keinen Unit-Test der Autorisierung.

Ein Fake-Modell kann vorherbestimmte Tool Calls erzeugen. So lässt sich zuverlässig testen, ob unbekannte Tools, ungültige Argumente, zu große Ergebnisse und verweigerte Berechtigungen korrekt behandelt werden. Ein echtes Modell dient anschließend dazu, die Wahrscheinlichkeit sinnvoller Entscheidungen zu messen. Trenne die nichtdeterministische Qualitätsbewertung von deterministischen Sicherheits- und Fachregeln. Ein Fehler bei einem harten Gate darf nicht durch eine gute durchschnittliche Modellbewertung kompensiert werden.

### Regression und Testintegrität

Bei einer Fehlerkorrektur sollte ein Regressionstest den ursprünglichen Fehler reproduzieren und nach der Änderung bestehen. Kontrolliere, ob er ohne die eigentliche Korrektur tatsächlich fehlschlägt. Ein Agent kann versehentlich Sollwerte an fehlerhaftes Verhalten anpassen oder Assertions entfernen. Die Tests selbst sind deshalb ein Review-Gegenstand. Führe wichtige Akzeptanztests aus einem vertrauenswürdigen Stand aus und erfasse Anzahl, Status, übersprungene Fälle und Exitcode.

Für ein Modell-Eval wiederhole Aufgaben unter gleicher Konfiguration und protokolliere Modellversion, Toolset, Kontextbudget und Eingabedaten. Ein einzelner erfolgreicher Lauf erlaubt keine zuverlässige Aussage über die allgemeine Erfolgsrate. Verwende getrennte Entwicklungs- und Abnahmedaten, damit Prompts nicht ausschließlich auf bekannte Beispiele optimiert werden. Quelle: [Testing in .NET](https://learn.microsoft.com/dotnet/core/testing/).

## Technische Diagnose und Entscheidung

**Diagnose: Ein Agenten-Eval ist sehr instabil.** Trenne Umgebungsfehler von Modellvariabilität. Wenn ein Tool gelegentlich nicht verfügbar ist oder sich Testdaten verändern, kann die gemessene Erfolgsrate nicht eindeutig dem Modell zugeordnet werden. Stabilisiere deterministische Komponenten mit Fakes und kontrollierten Fixtures. Für die eigentliche Modellevaluation werden reale Integrationen bewusst in einem zweiten Testbestand berücksichtigt. Wiederhole jede Aufgabe mehrfach und speichere Fehlerkategorien, statt lediglich eine durchschnittliche Punktzahl auszugeben. Ein Modell kann beispielsweise häufig die richtige Antwort liefern, aber gelegentlich ungültige Tool-Argumente erzeugen. Diese beiden Eigenschaften benötigen unterschiedliche Verbesserungen. Wenn ein Sicherheitsgate fehlschlägt, darf das Ergebnis nicht einfach durch weitere erfolgreiche Wiederholungen ausgeglichen werden. Ein reproduzierbarer Test des Policy-Runners bleibt unabhängig vom Modell erforderlich.

## Verständnisfrage mit Musterlösung

Wie testest du Retry ohne echte Wartezeit? Lösung: Zeitquelle und Delay-Strategie injizieren.

## Vertiefungsaufgabe

Nutze einen absichtlich eingebauten Fehler, um zu prüfen, dass der Test tatsächlich fehlschlägt.

[Kapitelübersicht und Quellen](README.md)
