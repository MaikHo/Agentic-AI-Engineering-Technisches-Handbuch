# 6.2 MCP

## Technische Grundlagen und Funktionsweise

MCP standardisiert Kommunikation zwischen Host, Clients und Servern auf Basis von JSON-RPC. Tools bieten Aktionen, Resources Daten und Prompts Vorlagen. Die Protokollrevision bestimmt Details von Discovery, Transport und Verbindungszustand. Die Revision 2026-07-28 führt einen zustandslosen Kern ein; ältere Revisionen verwenden einen Initialisierungs-Lifecycle.

## Durchgerechnetes oder praktisches Beispiel

Ein Host fragt Tool-Metadaten ab, das Modell schlägt einen Aufruf vor, die Host-Policy autorisiert ihn, der MCP-Client sendet `tools/call`, der Server liefert Inhalte. Die Modell-API bleibt eine separate Schnittstelle.

## Architekturentscheidungen, Grenzen und Risiken

Bei STDIO darf die Protokollausgabe nicht durch normale Logs beschädigt werden. HTTP benötigt passende Authentifizierung, Transportregeln und Versionskompatibilität.

## Technische Vertiefung

### MCP als Integrationsprotokoll

MCP trennt den Agent-Host von integrierten Diensten. Der Host verwaltet Benutzerinteraktion und Modellkontext; MCP-Clients vermitteln zu Servern, die definierte Fähigkeiten bereitstellen. Das Modell spricht im üblichen Aufbau nicht unmittelbar mit einem MCP-Server. Der Host übersetzt die angebotenen Tool-Metadaten in das Modellformat und leitet autorisierte Aufrufe über den Client weiter. Dadurch können mehrere Hosts denselben Server verwenden, ohne dessen Domänenlogik erneut zu implementieren.

Eine JSON-RPC-Anfrage besteht grundsätzlich aus `jsonrpc`, `method`, optionalen `params` und bei Requests einer `id`. Eine korrelierte Antwort enthält ein Ergebnis oder einen Fehler. Das folgende Beispiel zeigt nur die grundlegende Form einer Tool-Anfrage; es ist kein vollständiger Transport- oder Lifecycle-Trace für eine bestimmte Revision:

```json
{"jsonrpc":"2.0","id":17,"method":"tools/call","params":{"name":"get_status","arguments":{"id":"demo-01"}}}
```

Die MCP-Revision legt weitere Anforderungen fest. Ältere Versionen mit Initialisierung und Capability-Austausch dürfen nicht mit neueren zustandslosen Mechanismen vermischt werden. Für eine Implementierung müssen Client und Server auf eine gemeinsame unterstützte Revision und Transportform abgestimmt sein. Bei einem lokal gestarteten STDIO-Prozess gehören normale Logmeldungen nicht auf den Protokollkanal. Bei HTTP sind zusätzlich die Anforderungen an Authentifizierung, Origin-Prüfung, Verbindungsverhalten und Request-Metadaten der gewählten Revision zu beachten.

### Ressourcen, Tools und Prompts

Resources repräsentieren abrufbare Daten, Tools ausführbare Funktionen und Prompts wiederverwendbare Vorlagen. Die Existenz eines Tool-Eintrags beweist weder dessen Vertrauenswürdigkeit noch die Freigabe durch den Benutzer. Prüfe Serveridentität, Toolbeschreibungen, Schemaänderungen und effektive Rechte. Eine Toolbeschreibung eines fremden Servers ist selbst untrusted Input. Referenz: [MCP Architecture](https://modelcontextprotocol.io/docs/learn/architecture), [MCP Specification](https://modelcontextprotocol.io/specification/).

## Technische Diagnose und Entscheidung

**Diagnose: Ein MCP-Client kann einen Server erreichen, aber keine Tools laden.** Prüfe zuerst Transport und Protokollrevision. Ein erreichbarer HTTP-Endpunkt beweist nicht, dass Client und Server denselben Nachrichtenvertrag implementieren. Die Revision 2026-07-28 verwendet einen zustandslosen Kern ohne den älteren Initialisierungshandshake und ohne die frühere Session-ID im Wire-Format. Ältere Clients können weiterhin andere Lifecycle-Anforderungen besitzen. Unterscheide Protokollfehler, Authentifizierungsprobleme und fehlende fachliche Toolregistrierung. Verwende einen passenden Testclient für genau die unterstützte Revision. Bei lokalen Prozessservern kontrolliere Standardausgabe und Standardfehler getrennt. Die Migration auf eine neue Revision muss mit Integrationstests erfolgen, nicht allein durch Änderung eines Versionsstrings. Referenz: https://csharp.sdk.modelcontextprotocol.io/v2/concepts/stateless/stateless.html .

## Verständnisfrage mit Musterlösung

Wer entscheidet über die Ausführung? Lösung: der Host gemäß Policy; MCP allein ist keine Autorisierungsentscheidung.

## Vertiefungsaufgabe

Entwirf einen lesenden Statusserver; erlaube nur gezielt registrierte Operationen und begrenze Ausgabemengen.

[Kapitelübersicht und Quellen](README.md)
