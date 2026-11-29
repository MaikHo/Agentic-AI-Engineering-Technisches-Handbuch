# 2.3 Qwen Code

## Technische Grundlagen und Funktionsweise

Qwen Code ist ein Coding-Agent, der Modellanbindung und Entwicklungswerkzeuge in einer Laufzeit verbindet. Skills können zusätzliche Arbeitsanweisungen und Referenzen bereitstellen. Entscheidend ist, welche Fähigkeiten der konkret konfigurierte Provider und Host unterstützen.

## Durchgerechnetes oder praktisches Beispiel

Stelle einen isolierten Testordner mit einer Funktion und einem fehlschlagenden Test bereit. Vergleiche die Agentenausgabe mit dem tatsächlichen Teststatus und den geänderten Dateien.

## Architekturentscheidungen, Grenzen und Risiken

Nicht alle Modelle der Qwen-Familie unterstützen dieselben Schnittstellen; ein Anbietername bezeichnet nicht automatisch die tatsächlich eingesetzte Modellversion.

## Technische Vertiefung

### Modellfamilie, Client und Ausführungsmodus

Qwen Code ist nicht mit einem einzelnen Modell gleichzusetzen. Der Client verwaltet den Dialog und die Werkzeuge; der ausgewählte Provider liefert die Inferenz. Ein Modellwechsel kann sich auf Kontextgröße, Reasoning-Verhalten und Unterstützung strukturierter Tool-Aufrufe auswirken. Neben dem Modell ist daher die Konfiguration des Hosts Teil der reproduzierbaren Systembeschreibung. Halte Clientversion, Modellkennung, Provider, Freigabemodus und aktive Regeln fest. Geheimnisse wie API-Schlüssel gehören nicht in diese Dokumentation.

Die Qwen-Code-Dokumentation unterscheidet unter anderem einen Planungsmodus, einen Modus mit manueller Genehmigung riskanter Operationen und automatische Freigabemodi. Eine Beschleunigung des Workflows durch automatische Genehmigung bedeutet, dass Kontrollentscheidungen an eine weitere Laufzeitkomponente delegiert werden. Die Schutzwirkung hängt von der konkreten Implementierung und dem tatsächlichen Zugriffsumfang ab. Auch der Inhalt eines Skills kann riskante Befehle vorschlagen. Die Fähigkeit, einen Skill zu entdecken, ist deshalb nicht gleichbedeutend mit der Autorisierung seiner Aktionen.

### Diagnose in drei Schichten

Wenn ein Tool-Aufruf nicht funktioniert, überprüfe zunächst den Provider: Liefert das Modell überhaupt einen strukturierten Aufruf? Danach folgt der Client: Wird der Aufruf vollständig geparst und dem richtigen Tool zugeordnet? Zuletzt prüfe die Ausführung: War die Operation erlaubt und lieferte das Backend das erwartete Resultat? Bei einem Skill-Test eignet sich eine harmlose, eindeutig erkennbare Formatvorgabe. Sie kann zeigen, dass Informationen geladen wurden, beweist jedoch keine sichere Durchsetzung von Policies. Ein Debug-Log sollte keine Zugangsdaten oder vollständigen vertraulichen Prompts enthalten.

Quellen: [Approval Mode](https://qwenlm.github.io/qwen-code-docs/en/users/features/approval-mode/), [Agent Skills](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/).

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Welche Aufgaben sollen im Planungsmodus stattfinden?** Eine Untersuchung von Anforderungen, Quellcode oder Architektur sollte zunächst ohne mutierende Werkzeuge möglich sein. Wenn der Benutzer anschließend die Umsetzung genehmigt, kann der Host einen passenden Ausführungsmodus verwenden. Automatische Dateiänderungen und automatische Shell-Genehmigungen haben unterschiedliche Risiken und müssen getrennt bewertet werden. Eine sinnvolle Abnahme prüft nicht nur die im Interface angezeigte Modusbezeichnung, sondern das effektive Verhalten bei einem harmlosen Dateischreibversuch und einem Prozessstart. Bei mehreren installierten Extensions sind deren eigene Tools und Rechte ebenfalls zu berücksichtigen. Wenn ein Skill unerwartet aktiv wird, prüfe seine Herkunft, Beschreibung und Namensauflösung, bevor du die Regeln dauerhaft veränderst.

## Verständnisfrage mit Musterlösung

Wie überprüfst du, ob ein Skill geladen wurde? Lösung: Laufzeitdiagnose oder Trace prüfen und ein kontrolliertes Verhalten testen, nicht nur die Selbstauskunft des Modells.

## Vertiefungsaufgabe

Teste einen Skill mit einer klaren Beschreibung; prüfe, ob er bei einer passenden und einer unpassenden Aufgabe aktiviert wird.

[Kapitelübersicht und Quellen](README.md)
