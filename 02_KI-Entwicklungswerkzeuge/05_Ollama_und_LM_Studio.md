# 2.5 Ollama und LM Studio

## Technische Grundlagen und Funktionsweise

Ollama und LM Studio können lokale Modellinferenz bereitstellen; sie sind nicht automatisch vollständige Agent-Orchestratoren. Der Client sendet eine strukturierte Anfrage an eine HTTP-Schnittstelle. Die Runtime lädt Gewichte, tokenisiert, plant die Berechnung und streamt gegebenenfalls Ausgabefragmente.

## Durchgerechnetes oder praktisches Beispiel

Teste zunächst einen einfachen Chat-Aufruf, danach einen Tool-Call mit trivialem JSON-Schema. Prüfe die tatsächlich zurückgegebenen Felder und ob Streaming-Teile korrekt zusammengesetzt werden.

## Architekturentscheidungen, Grenzen und Risiken

Ein OpenAI-kompatibler Endpunkt implementiert nicht zwingend alle Funktionen der ursprünglichen API. Modellformat, Template, Kontext und Serverkonfiguration beeinflussen Verhalten.

## Technische Vertiefung

### API-Server für lokale Modelle

Ollama und LM Studio stellen Schnittstellen zur lokalen Modellausführung bereit. Ein Client muss nicht selbst Modellgewichte laden, Tensoroperationen implementieren oder GPU-Speicher verwalten. Er sendet Requests an den Modellserver, der ein Modell lädt, die Eingabe vorbereitet und die Inferenz ausführt. Welche Dateiformate, GPU-Backends und Kontextoptionen unterstützt werden, hängt vom jeweiligen Server und der Modellarchitektur ab. Ein API-Server kann für mehrere Anwendungen als gemeinsam genutzte Ressource dienen; dann konkurrieren Requests um Modell- und Cache-Speicher.

Ollama besitzt eine eigene API; LM Studio bietet unter anderem OpenAI-kompatible Endpunkte. Auch Ollama bietet Kompatibilität für bestimmte OpenAI-API-Funktionen. Kompatibilität bedeutet in diesem Zusammenhang nicht vollständige Gleichheit der APIs. Teste Streaming, Tool-Aufrufe, JSON-Ausgaben und Nutzungsmetadaten explizit. Unter Last können Modellladezeiten, Queueing oder Kontextverkleinerung auftreten. Die vom Client angeforderte Kontextlänge muss mit der Serverkonfiguration und den verfügbaren Ressourcen vereinbar sein.

### Isolation und Fehlerdiagnose

Ein Server sollte zunächst nur an die Loopback-Schnittstelle gebunden sein, wenn keine entfernten Clients benötigt werden. Für LAN-Zugriffe sind Netzgrenzen, Authentifizierung und verschlüsselte Verbindungen gesondert zu planen. Ein Test mit einem Minimalrequest trennt Netzwerkfehler von Modellfehlern. Erfolgt keine Antwort, unterscheide Verbindungsaufbau, HTTP-Status, Zeit bis zum ersten Token und vollständige Laufzeit. Prüfe Modellladezustand und Ressourcenverbrauch parallel. Ein längeres Timeout löst keine Out-of-Memory-Situation.

Quellen: [Ollama API](https://docs.ollama.com/api/introduction), [LM Studio Developer Documentation](https://lmstudio.ai/docs/developer).

## Technische Diagnose und Entscheidung

**Diagnose: Ein lokaler Server reagiert bei mehreren Clients unzuverlässig.** Erfasse die Anzahl aktiver Requests, die geladenen Modelle, GPU-Speicher und Warteschlangenzeit. Zwei verschiedene Modelle können gemeinsam mehr Speicher beanspruchen als eine Instanz mit zwei Sequenzen. Bei Modellwechseln entstehen zusätzliche Lade- und Entladezeiten. Eine geeignete Abhilfe kann die Begrenzung paralleler Aufrufe oder ein einheitliches Modellprofil sein; ein längeres Timeout verschiebt das Problem möglicherweise nur. Prüfe getrennt die direkte HTTP-Verbindung und die Clientintegration. Ein erfolgreicher Request aus einer lokalen Shell beweist nicht, dass ein entfernter Client dieselbe Adresse erreichen darf. Die Bind-Adresse, Firewall und gegebenenfalls ein authentifizierter Reverse Proxy sind unabhängig von der eigentlichen Modellkonfiguration zu prüfen.

## Verständnisfrage mit Musterlösung

Warum kann ein Modell trotz funktionierendem Chat keine Tools zuverlässig nutzen? Lösung: Tool-Training, Chat-Template oder API-Übersetzung können ungeeignet sein.

## Vertiefungsaufgabe

Sende denselben Chat-Request über einen Adapter an beide Server und prüfe Antwortschema, Fehler und Timeout.

[Kapitelübersicht und Quellen](README.md)
