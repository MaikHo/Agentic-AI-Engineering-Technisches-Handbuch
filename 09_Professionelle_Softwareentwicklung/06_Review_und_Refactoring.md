# 9.6 Review und Refactoring

## Technische Grundlagen und Funktionsweise

Code-Review beurteilt Verhalten, Wartbarkeit, Sicherheit und Kompatibilität. Refactoring verändert interne Struktur ohne beabsichtigte Änderung beobachtbaren Verhaltens. Ein Agent darf solche Arbeiten nicht ungefragt mit Featureänderungen vermischen.

## Durchgerechnetes oder praktisches Beispiel

Vor Extraktion einer Klasse sichern Characterization Tests bestehendes Verhalten. Nach Änderung werden Tests, Diff und öffentliche API geprüft.

## Architekturentscheidungen, Grenzen und Risiken

Bestehende Tests können Lücken haben. Review muss auch Grenzfälle, Nebenwirkungen und Datenmigrationen betrachten.

## Technische Vertiefung

### Review und Refactoring voneinander abgrenzen

Ein Review bewertet eine bestehende Änderung anhand fachlicher Anforderungen, Architekturgrenzen, Sicherheit und Testbarkeit. Ein Refactoring verändert die interne Struktur, während das beobachtbare Verhalten erhalten bleiben soll. Eine Fehlerkorrektur verändert dagegen absichtlich bestimmtes Verhalten. Werden diese Änderungsarten vermischt, wird der Diff größer und die Ursache späterer Regressionen schwerer erkennbar. Bei einem Agentenauftrag sollte deshalb klar sein, ob nur Befunde erwartet werden oder tatsächlich Codeänderungen erlaubt sind.

Ein Reviewer benötigt Zugriff auf die Spezifikation, den Patch und relevante umgebende Dateien. Eine bloße Analyse des Diffs kann Abhängigkeiten oder unbeabsichtigte API-Änderungen übersehen. Befunde sollten konkrete Fundstellen, reproduzierbare Auswirkungen und begründete Schweregrade enthalten. Der Reviewer sollte nicht jede stilistische Präferenz als Fehler behandeln. Ein zweites Modell kann zusätzliche Perspektiven liefern, bleibt aber selbst fehleranfällig und muss anhand von Belegen geprüft werden.

### Sicheres Refactoring

Beginne mit einer Baseline der bestehenden Tests. Wähle eine kleine, zusammenhängende Strukturänderung, etwa das Extrahieren der Policy aus einem Tool Runner. Verändere keine öffentlichen Verträge ohne separate Entscheidung. Nach der Änderung laufen dieselben Tests; bei Performance-relevanten Pfaden werden zusätzlich relevante Messwerte verglichen. Ein Tool für statische Analyse kann beispielsweise neue unerreichbare Pfade oder potenzielle Nullreferenzen melden, ersetzt aber kein Domänenverständnis.

Automatische Reviews eignen sich besonders für wiederholbare Prüfungen und Hinweise. Eine vollständig autonome Änderung sämtlicher vorgeschlagener Befunde ist riskant, weil manche Hinweise falsch oder widersprüchlich sind. Verwende eine Liste akzeptierter Befunde als Eingabe für den Implementierungsschritt und dokumentiere, welche bewusst nicht umgesetzt wurden. Dadurch bleibt der Änderungsumfang nachvollziehbar.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Der Reviewer findet zehn Probleme unterschiedlicher Schwere.** Ordne Befunde nach tatsächlicher Auswirkung, Belegqualität und Änderungsrisiko. Ein reproduzierbarer Fehler bei einer Autorisierungsprüfung hat eine andere Priorität als eine optionale Namensänderung. Prüfe, ob die geforderten Korrekturen innerhalb des genehmigten Scopes liegen. Größere Architekturänderungen können einen eigenen Task benötigen. Wenn mehrere Review-Befunde dieselbe Ursache besitzen, sollte der Implementierer die gemeinsame Ursache beheben, statt zehn unabhängige Patches zu erzeugen. Nach jeder zusammenhängenden Änderung laufen die relevanten Regressionstests. Bewahre abgelehnte oder zurückgestellte Befunde mit Begründung auf, damit sie nicht in jeder weiteren Review-Runde erneut vorgeschlagen werden. So bleibt der Prozess kontrollierbar, ohne dass jeder Modellhinweis unmittelbar eine Codeänderung auslöst.

## Verständnisfrage mit Musterlösung

Ein Refactoring ändert einen öffentlichen Rückgabetyp. Lösung: als API-Änderung behandeln und separat beurteilen.

## Vertiefungsaufgabe

Fordere Findings mit Dateipfad, Auswirkung und reproduzierbarem Beispiel; prüfe API-Kompatibilität vor und nach dem Refactoring.

[Kapitelübersicht und Quellen](README.md)
