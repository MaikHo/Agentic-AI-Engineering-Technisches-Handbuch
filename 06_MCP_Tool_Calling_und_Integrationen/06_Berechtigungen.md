# 6.6 Berechtigungen

## Technische Grundlagen und Funktionsweise

Berechtigungen sollten identitäts-, aktions- und ressourcenbezogen geprüft werden. Tool-Registrierung bestimmt, was sichtbar ist; Autorisierung bestimmt, was tatsächlich ausgeführt werden darf. Eine Genehmigung muss an die konkrete Aktion gebunden sein.

## Durchgerechnetes oder praktisches Beispiel

Ein Tool darf Dateien in `/work/output` anlegen, nicht im gesamten Home-Verzeichnis. Prüfe kanonischen Pfad und Symlink-Verhalten; ergänze die Regel durch Dateisystemisolation.

## Architekturentscheidungen, Grenzen und Risiken

Pfadprüfungen allein können TOCTOU-Rennen haben. Betriebssystemgrenzen sind robuster als rein textuelle Filter.

## Technische Vertiefung

### Autorisierung an jeder Werkzeuggrenze

Eine MCP-Verbindung oder ein API-Token stellt zunächst eine technische Kommunikationsmöglichkeit her. Ob ein bestimmter Benutzer eine bestimmte Ressource lesen oder verändern darf, ist eine separate Autorisierungsfrage. Ein Tool kann intern weitere Dienste aufrufen; diese sollten nach Möglichkeit eine passend eingeschränkte Identität verwenden. Andernfalls entsteht ein Confused-Deputy-Problem: Ein Agent mit umfassenden Backend-Rechten führt im Auftrag eines Benutzers eine Aktion aus, die dieser selbst nicht durchführen dürfte.

Definiere eine Policy anhand von Subjekt, Aktion, Ressource und Kontext. Für eine Dateioperation zählen beispielsweise authentifizierter Benutzer, `read` oder `write`, kanonischer Zielpfad und Workspace-ID. Bei einer externen Nachricht zählen Empfänger und freigegebener Inhalt. Eine Benutzerfreigabe muss an den konkreten Aktionsvorschlag gebunden sein; verändert sich das Ziel oder die Nutzlast, ist die Freigabe nicht mehr gültig. Pfadprüfung und Zugriff sollten möglichst auf derselben tatsächlich geöffneten Ressource erfolgen, um Symlink- und Race-Condition-Probleme zu vermeiden.

### Entscheidungstabelle

| Aktion | Standardentscheidung |
|---|---|
| Öffentliche Statusdaten lesen | erlauben, falls Tool und Nutzer berechtigt |
| Vertrauliche Daten exportieren | zusätzliche Daten- und Zielprüfung |
| Unbekannten Prozess starten | blockieren oder konkrete Genehmigung |
| Berechtigungen verändern | separater administrativer Pfad |

Teste Autorisierung mit absichtlich gefälschten Modellargumenten. Ein Tool darf nicht auf eine vom Modell behauptete Benutzerrolle vertrauen. Für jeden Subagenten und jede Integration muss nachvollziehbar sein, welche Rechte effektiv vorhanden sind. Ein protokollierter Ablehnungsgrund erleichtert die Diagnose, ohne dem Modell geheime interne Policy-Details zu offenbaren.

## Technische Diagnose und Entscheidung

**Abnahmetest: Ein Agent soll Daten für einen berechtigten Benutzer abrufen.** Erstelle zwei Testidentitäten mit getrennten Ressourcen. Ein Zugriff mit einer erlaubten Identität muss funktionieren; der Zugriff auf die jeweils andere Ressource muss scheitern. Simuliere zusätzlich einen Modellvorschlag, der einen anderen Mandanten oder eine administrative Rolle als Argument behauptet. Der Backenddienst darf diese Angaben nicht als Authentifizierung verwenden. Prüfe auch einen Subagenten und einen alternativen MCP-Server, sofern sie dieselbe Ressource erreichen können. Wenn der Zugriff an einem anderen Integrationsweg gelingt, ist die Schutzgrenze falsch platziert. Ein Audit-Eintrag sollte die authentifizierte Identität, Aktion, Ressource und Entscheidung erfassen, aber nicht sämtliche vertraulichen Daten. Dieser Test demonstriert Autorisierung unabhängig von der Qualität des Sprachmodells.

## Verständnisfrage mit Musterlösung

Kann eine frühere Freigabe für eine andere Datei gelten? Lösung: nur falls die Policy explizit einen passenden Geltungsbereich definiert.

## Vertiefungsaufgabe

Teste denselben Aufruf als berechtigter und unberechtigter Benutzer, auch bei manipulierten Argumenten.

[Kapitelübersicht und Quellen](README.md)
