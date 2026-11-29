# 2.2 OpenCode

## Technische Grundlagen und Funktionsweise

OpenCode trennt Agent-Oberfläche und Modellprovider; je nach Konfiguration können verschiedene Modelle und Werkzeuge eingesetzt werden. Eine abstrakte Toolbeschreibung wird vom Host in das vom Provider erwartete Format übersetzt. Unterschiedliche Modelle können bei gleichem Tool unterschiedliche Argumente erzeugen.

## Durchgerechnetes oder praktisches Beispiel

Vergleiche zwei Provider mit demselben Repository und denselben drei Aufgaben: Symbol finden, Test schreiben, Fehler erklären. Halte erlaubte Tools und Budgets konstant, protokolliere erfolgreiche Aufrufe und Testresultate.

## Architekturentscheidungen, Grenzen und Risiken

Providerwechsel ist keine Garantie für identisches Verhalten. Chat-Templates, Tool Calling, Kontextlimits und Streaming unterscheiden sich.

## Technische Vertiefung

### Provider-Abstraktion und Agentenkonfiguration

Ein Coding-Host mit mehreren Providern benötigt eine Übersetzungsschicht zwischen seinem internen Nachrichtenmodell und den externen APIs. Eine logische Nachricht kann Text, Tool-Aufrufe, strukturierte Ergebnisse und Metadaten enthalten. Der Adapter muss IDs, Rollen, Stop-Gründe und Fehler semantisch erhalten. Ein OpenAI-kompatibler HTTP-Endpunkt garantiert noch nicht, dass alle optionalen Parameter oder Tool-Verfahren korrekt unterstützt werden. Prüfe daher Fähigkeiten anhand kleiner reproduzierbarer Requests, nicht nur anhand erfolgreicher Authentifizierung.

Bei OpenCode sind Agentenrollen und Providerkonfiguration getrennte Konzepte. Ein Analyseagent kann andere Werkzeuge als ein Implementierungsagent benötigen. Die aktuelle Dokumentation unterscheidet zudem V1- und V2-Konfigurationssyntax. Beispielsweise variieren Bezeichnungen von Permission- und Tool-Feldern. Verlasse dich nicht auf ein kopiertes Beispiel aus einer anderen Version. Besonders wichtig: Laut aktueller Dokumentation kann ein Subagent eigene Berechtigungen besitzen; die Rechte des Hauptagenten stellen nicht automatisch eine Obergrenze für ihn dar. Dies ist beim Aufbau einer lesenden Analysepipeline zu berücksichtigen.

### Reproduzierbarer Vergleich

Frieren wir für einen Test Repository-Commit, Aufgabe, Tool-Policy, maximale Laufzeit und erwartetes Ergebnis ein. Provider A und B führen jeweils drei identische Testläufe aus. Erfasst werden korrekte Fundstellen, ungültige Tool-Argumente, Zugriff auf nicht relevante Dateien, Zeit und Kosten. Unterschiede können am Modell, am Chat-Template oder an der Adapterimplementierung liegen. Ein isolierter Tool-Call-Test erleichtert die Ursachenanalyse. Erst danach sollte ein Provider produktiv ersetzt werden.

Quellen: [OpenCode Agents](https://opencode.ai/docs/agents/), [Providers](https://opencode.ai/docs/providers/), [Permissions](https://opencode.ai/docs/permissions/).

## Technische Diagnose und Entscheidung

**Diagnose: Ein alternativer Provider antwortet mit Text statt einem Tool Call.** Überprüfe, ob das Modell Tool Calling unterstützt, der Provider das angeforderte Schema akzeptiert und der Host das Antwortformat korrekt interpretiert. Ein gewöhnlicher Chat-Request ohne Tools kann trotz fehlender Tool-Kompatibilität funktionieren. Erstelle eine minimale Funktion mit einem einzigen String-Parameter und einer bekannten Antwort. Teste zuerst den Provider direkt, danach denselben Vorgang über OpenCode. Stimmen die Rohantworten nicht überein, liegt die Ursache wahrscheinlich in der Integration oder Konfiguration. Bei einem korrekten Call mit falschen Argumenten ist eher die Modellqualität oder Toolbeschreibung zu prüfen. Protokolliere die Unterschiede ohne Zugangsdaten und verwende keine Konfiguration aus einer anderen Client-Hauptversion ungeprüft.

## Verständnisfrage mit Musterlösung

Was muss bei einem Modellwechsel erneut geprüft werden? Lösung: mindestens Tool-Schemata, Kontextbudget, Fehlerverhalten und Aufgabenqualität.

## Vertiefungsaufgabe

Erfasse installierte Version, Provider und erlaubte Tools. Teste erst einen lesenden Agenten und anschließend einen isolierten Schreibvorgang.

[Kapitelübersicht und Quellen](README.md)
