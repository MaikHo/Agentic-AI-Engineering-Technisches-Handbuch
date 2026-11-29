# 2.4 Codex

## Technische Grundlagen und Funktionsweise

Codex ist ein Entwicklungsagent, dessen Host Modellantworten mit Repository-Werkzeugen verbindet. Ein Agent kann Änderungen vorschlagen, Tests starten und Ergebnisse auswerten. Der Code im Arbeitsverzeichnis ist die relevante externe Zustandsquelle, nicht die Beschreibung des Modells.

## Durchgerechnetes oder praktisches Beispiel

Definiere eine Aufgabe mit einem reproduzierbaren Fehler, einer Akzeptanzbedingung und einem erlaubten Änderungsbereich. Prüfe `git diff`, Testausgabe und Exitcode, bevor das Ergebnis übernommen wird.

## Architekturentscheidungen, Grenzen und Risiken

Autonome Ausführung spart Interaktionen, vergrößert aber die Wirkung fehlerhafter Entscheidungen. Sandbox, Netzwerkregeln und Genehmigungen müssen zur Aufgabe passen.

## Technische Vertiefung

### Die Ausführungsumgebung ist Teil des Systems

Bei einem Coding-Agenten unterscheidet man den Modellaufruf, den Harness, den Workspace und die Werkzeuge. Der Harness übernimmt das Parsen von Werkzeugvorschlägen, die Laufzeitsteuerung, das Speichern von Zuständen und den Umgang mit Benutzerfreigaben. Der Workspace ist der konkrete Dateisystemausschnitt, in dem ein Agent arbeitet. Ob die Ausführung lokal oder in einer gehosteten Umgebung stattfindet, beeinflusst, welche Dateien, Secrets, Netzwerkziele und Build-Werkzeuge verfügbar sind. Eine fehlende Abhängigkeit in der Umgebung ist daher nicht automatisch ein Modellfehler.

Ein geeigneter Auftrag beschreibt das Ziel und seine überprüfbaren Grenzen. Statt „Verbessere das Projekt“ kann die Aufgabe lauten: „Behebe die falsche Behandlung leerer Eingaben in Parser.cs, erhalte die öffentliche API und ergänze einen Regressionstest.“ Ein Agent kann daraus eine Abfolge von Lesezugriffen, Änderung und Testausführung erzeugen. Der Host sollte bei einer Erweiterung des Änderungsbereichs erneut eine Entscheidung verlangen. Die Integration des resultierenden Patches ist ein separater Schritt.

### Vergleich von lokaler und gehosteter Ausführung

Lokal sind Build-Cache und Entwicklungsumgebung häufig bereits vorhanden, während eine isolierte Remote-Umgebung besser reproduzierbar sein kann. Letztere benötigt eine klare Abhängigkeitsdefinition und kontrollierten Netzwerkzugang. In beiden Fällen ist zu prüfen, ob eine Sandbox wirklich auf Betriebssystemebene begrenzt oder nur durch eine Modellanweisung simuliert wird. Verlasse dich nicht auf einen erfolgreichen Testlauf, wenn Tests deaktiviert oder Sollwerte verändert wurden: Prüfe den Diff und führe die ursprünglichen Regressionstests unabhängig aus. Dokumentation: [Codex](https://github.com/openai/codex).

## Technische Diagnose und Entscheidung

**Diagnose: Der gleiche Auftrag gelingt lokal, aber nicht in einer gehosteten Umgebung.** Vergleiche Ausgangscommit, Betriebssystem, SDK-Version, Umgebungsvariablen, Netzwerkregeln und installierte Buildwerkzeuge. Ein fehlender Compiler oder Paketcache ist ein Umgebungsproblem, kein Beweis für schlechtere Modellqualität. Erstelle ein kleines reproduzierbares Setup und führe die erwarteten Tests auch ohne Agent aus. Danach kann der Agent die gleiche Aufgabe unter bekannten Voraussetzungen bearbeiten. Falls ein Build externe Pakete benötigt, dokumentiere, welche registrierten Quellen erlaubt sind. Vermeide, aus Bequemlichkeit den gesamten Netzwerkzugriff freizugeben. Bewerte am Ende den Patch relativ zum identischen Ausgangsstand. Der Agent darf eine fehlende Testmöglichkeit nicht als bestandenen Test melden.

## Verständnisfrage mit Musterlösung

Ein Agent meldet alle Tests grün, aber der Prozess liefert Exitcode 1. Lösung: Aufgabe nicht akzeptieren; tatsächliche Prozessausgabe untersuchen.

## Vertiefungsaufgabe

Prüfe mit einer harmlosen Testdatei außerhalb des Arbeitsverzeichnisses, ob die gewählte Sandbox Zugriffe zuverlässig verhindert.

[Kapitelübersicht und Quellen](README.md)
