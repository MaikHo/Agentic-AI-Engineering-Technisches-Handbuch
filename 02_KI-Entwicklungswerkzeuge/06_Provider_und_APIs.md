# 2.6 Provider und APIs

## Technische Grundlagen und Funktionsweise

Ein Provider-Adapter übersetzt eine interne Anfrage in das API-Format des jeweiligen Modellservers. Die Anwendung sollte Nachrichtenrollen, Tool-Definitionen, Usage, Abbruch und Fehler normalisieren, ohne Unterschiede zu verschleiern. Streaming braucht einen Parser für Teilnachrichten; ein fragmentiertes JSON-Argument ist noch kein vollständiger Aufruf.

## Durchgerechnetes oder praktisches Beispiel

Ein Adapter liefert `ModelResponse` mit Text, ToolCalls und Usage. Bei Timeout gibt er einen typisierten Fehler zurück; der Orchestrator entscheidet über Wiederholung.

## Architekturentscheidungen, Grenzen und Risiken

Eine kleinste gemeinsame Schnittstelle ist portabel, kann aber spezifische Funktionen verlieren. Capability Flags und separate Erweiterungen lösen diesen Konflikt.

## Technische Vertiefung

### Eine stabile interne Schnittstelle

Die Geschäftslogik eines Agentensystems sollte nicht unmittelbar von einem bestimmten JSON-Format eines Providers abhängen. Definiere einen internen Request mit Nachrichten, verfügbaren Tools, Antwortbudget und Modellprofil; die Antwort enthält Text, Tool-Calls, Nutzungsdaten und Abschlussgrund. Ein Adapter übersetzt diese Strukturen. Bei unbekannten Eigenschaften muss er explizit entscheiden, ob sie verworfen, abgelehnt oder als Metadaten weitergeführt werden. Insbesondere dürfen sicherheitsrelevante Felder nicht stillschweigend verloren gehen.

```mermaid
flowchart LR
 A[Anwendungslogik] --> P[Model Port]
 P --> X[Adapter A]
 P --> Y[Adapter B]
 X --> C[Cloud API]
 Y --> L[Lokaler Modellserver]
```

**Streaming:** Ein Server kann Text und Tool-Argumente in vielen Ereignissen übermitteln. Der Adapter sammelt Argumentfragmente nach Tool-Call-ID, bis der Aufruf vollständig ist. Erst dann wird JSON geparst und validiert. Bei einer unterbrochenen Verbindung darf aus einem unvollständigen Fragment keine Aktion ausgelöst werden. Abbruchsignale sollten durch sämtliche asynchronen Schichten an den HTTP-Request weitergegeben werden.

**Fehlersemantik:** Netzwerkfehler, Rate Limits, ungültige Eingabe und Modellverweigerung benötigen verschiedene Strategien. Ein 429-Status kann einen zeitlich begrenzten Retry rechtfertigen; eine ungültige Authentifizierung erfordert eine Konfigurationskorrektur. Bei einem bereits ausgeführten externen Tool ist ein Retry gefährlicher als bei einer reinen Inferenz. Teste Adapter mit gespeicherten HTTP-Fixtures und einem Fake-Modell. Eine Capability-Matrix sollte pro Kombination aus Provider und Modell dokumentieren, ob Tools, strukturierte Antworten, Streaming, Nutzungsdaten und Abbruch unterstützt werden.

## Technische Diagnose und Entscheidung

**Diagnose: Der Provider sendet einen unbekannten Abschlussgrund.** Ein Adapter sollte nicht jeden unbekannten Stop-Grund automatisch als Erfolg interpretieren. Bewahre die ursprüngliche Information als diagnostische Metadaten auf und verwende einen expliziten unbekannten Status. Ist eine strukturierte Ausgabe abgeschnitten, muss sie als unvollständig gelten. Ein Tool-Aufruf darf erst nach vollständiger Dekodierung ausgelöst werden. Bei einem 429-Fehler können begrenzte Retries mit Backoff und Jitter sinnvoll sein; bei einem Schemafehler ist ein Korrekturpfad nötig. Füge Adaptertests für solche Fälle hinzu, einschließlich fehlender Nutzungsdaten und unbekannter Zusatzfelder. Je komplexer die interne Abstraktion wird, desto wichtiger sind dokumentierte Capability-Grenzen. Nicht unterstützte Features sollten nicht stillschweigend als unterstützt erscheinen.

## Verständnisfrage mit Musterlösung

Wie behandelst du einen nicht unterstützten Tool-Call? Lösung: als expliziten Capability-Fehler, nicht als scheinbar erfolgreiche Textantwort.

## Vertiefungsaufgabe

Definiere SupportsTools, SupportsJson und MaxContext als Konfiguration; lehne nicht unterstützte Anfragen vor dem Netzwerkaufruf ab.

[Kapitelübersicht und Quellen](README.md)
