# 10.3 Secrets

## Technische Grundlagen und Funktionsweise

Secrets sind Zugangsdaten, deren Offenlegung Rechte überträgt. Sie gehören nicht in Prompts, Repositorys oder ungeschützte Logs. Der Host kann einen Secret Store nutzen und den Schlüssel erst bei einem autorisierten Adapteraufruf einsetzen.

## Durchgerechnetes oder praktisches Beispiel

Ein Modell wählt `query_inventory`; der Adapter lädt einen DB-Token aus dem Secret Store. Die Modellanfrage enthält weder Token noch Connection String.

## Architekturentscheidungen, Grenzen und Risiken

Umgebungsvariablen können über Prozessdiagnose oder Child-Prozesse offengelegt werden. Rotation und kurze Gültigkeit reduzieren Folgen.

## Technische Vertiefung

### Secret Management entlang des gesamten Datenflusses

API-Schlüssel, Passwörter, private Schlüssel und Sitzungstokens ermöglichen Zugriffe auf externe Ressourcen. Sie sind keine gewöhnlichen Kontextinformationen und sollten einem Modell möglichst nicht als Text bereitgestellt werden. Stattdessen erhält ein vertrauenswürdiger Adapter Zugriff auf das benötigte Secret und verwendet es serverseitig für einen eng begrenzten Request. So kann der Agent eine fachliche Operation anfordern, ohne die verwendeten Zugangsdaten zu kennen. Umgebungsvariablen sind eine Möglichkeit der Übergabe, aber kein vollständiger Secret Store: Prozesse, Crash Dumps, Debugausgaben oder unpassend gestartete Unterprozesse können sie offenlegen.

Ein Secret Manager verwaltet Zugriff, Versionierung und Rotation. Kurzlebige Tokens reduzieren die Folgen eines Verlusts, sofern ihre Geltungsbereiche begrenzt sind. Jedes Secret sollte einer konkreten technischen Identität und einem Zweck zugeordnet sein. Gemeinsame, dauerhaft gültige Administrator-Schlüssel erhöhen den möglichen Schaden und erschweren die Zuordnung von Aktionen.

### Schutzmaßnahmen und Fehlerreaktion

Verwende eine explizite Allowlist für Umgebungsvariablen, die an Tools und Sandboxprozesse übergeben werden. Logge nur notwendige Metadaten. Fehlermeldungen dürfen weder vollständige Authorization-Header noch Connection Strings enthalten. Prüfe Repository und Buildartefakte auf versehentlich gespeicherte Secrets; eine nachträgliche Entfernung aus der aktuellen Datei beseitigt eine bereits veröffentlichte Git-Historie nicht automatisch. Ein kompromittierter Schlüssel muss unabhängig davon widerrufen oder rotiert werden.

Ein Test mit einem künstlichen Secret überprüft, dass es weder im Modellrequest noch in Trace-Attributen, Tool-Ergebnissen oder exportierten Logs erscheint. Füge absichtlich einen fehlschlagenden Backend-Request hinzu, um auch den Fehlerpfad zu prüfen. Die sichere Standardreaktion auf fehlende Zugangsdaten ist ein kontrollierter Fehler, nicht die Aufforderung an das Modell, im Dateisystem nach Alternativen zu suchen.

## Technische Diagnose und Entscheidung

**Diagnose: Zugangsdaten erscheinen in einem Fehlerprotokoll.** Untersuche, welche Komponente den Wert in eine Nachricht übernommen hat: HTTP-Client, Ausnahmebehandlung, Tool-Ausgabe oder Trace-Exporter. Begrenze das Logging auf notwendige Metadaten und verwende gezielte Redaction an vertrauenswürdigen Ausgabepunkten. Die beste Schutzmaßnahme ist, ein Secret gar nicht erst in den Modellkontext oder das allgemeine Fehlerobjekt aufzunehmen. Bei einem tatsächlich offengelegten Schlüssel ist eine Rotation beziehungsweise ein Widerruf erforderlich; das Löschen einer Logzeile allein reicht nicht. Prüfe auch Weiterleitungen an zentrale Logsysteme und Backups. Nutze für Regressionstests künstliche Marker, deren Auftreten zuverlässig gesucht werden kann. So lässt sich der vollständige Datenfluss testen, ohne reale Zugangsdaten erneut zu gefährden.

## Verständnisfrage mit Musterlösung

Ein Token wurde versehentlich geloggt. Lösung: Zugriff begrenzen, Token rotieren und Vorfall untersuchen.

## Vertiefungsaufgabe

Lege einen Dummy-Schlüssel an und prüfe, ob Logs und Fehlermeldungen ihn maskieren.

[Kapitelübersicht und Quellen](README.md)
