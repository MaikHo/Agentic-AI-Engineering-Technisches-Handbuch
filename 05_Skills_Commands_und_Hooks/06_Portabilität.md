# 5.6 Portabilität

## Technische Grundlagen und Funktionsweise

Portabilität verlangt Trennung zwischen fachlichen Regeln und hostspezifischer Integration. Ein gemeinsames Skill-Format kann die Wiederverwendung erleichtern, aber Berechtigungsmodelle, Hooks, Suchpfade und Kommando-Syntax bleiben unterschiedlich.

## Durchgerechnetes oder praktisches Beispiel

Halte eine neutrale Prüfprozedur als Markdown und ergänze für jeden Host eine kleine Konfiguration. Führe dieselben Testfälle bei jedem Adapter aus.

## Architekturentscheidungen, Grenzen und Risiken

Vermeide den kleinsten gemeinsamen Nenner, wenn dadurch Sicherheitsfunktionen verloren gehen. Dokumentiere Abweichungen explizit.

## Technische Vertiefung

### Portabilität und Abhängigkeiten

Eine standardisierte Skill-Struktur erhöht die Wiederverwendbarkeit zwischen Agenten-Hosts. Sie garantiert aber nicht, dass die gleiche Arbeitsanweisung überall identisch ausgeführt wird. Ein Skill kann beispielsweise das Tool `read_file` voraussetzen, während ein anderer Host einen abweichenden Namen, andere Parameter oder nur einen Shell-Zugriff anbietet. Relative Pfade, Umgebungsvariablen, Python-Interpreter und Betriebssystemunterschiede sind weitere Integrationspunkte.

Trenne daher den fachlichen Kern von der Host-Anbindung. Der Kern beschreibt Zweck, Voraussetzungen, Ablaufschritte und Akzeptanzkriterien. Ein kleiner Adapter beschreibt, welche konkreten Tools und Commands im jeweiligen Host verwendet werden. Skripte deklarieren ihre Abhängigkeiten und sollten mit kleinen, bekannten Eingaben unabhängig vom Modell getestet werden. Eine lockere Textanweisung mit „verwende das passende Werkzeug“ ist portabel, aber weniger reproduzierbar als ein klar dokumentierter Tool-Vertrag.

### Konformitätstest

Lege für jeden Skill einen Satz Beispielaufgaben an. Führe dieselben Aufgaben auf beiden Zielhosts aus und prüfe, ob das erwartete Ergebnisformat eingehalten und die erlaubten Aktionsgrenzen respektiert werden. Erhebe zusätzlich Tool-Fehler und Kontextverbrauch. Wenn der zweite Host kein notwendiges Tool unterstützt, muss der Skill entweder eine alternative sichere Methode angeben oder kontrolliert abbrechen. Eine stille Ersetzung durch beliebige Shell-Befehle kann den erlaubten Berechtigungsumfang verändern.

Versioniere die kompatiblen Host-Versionen und prüfe Änderungen an der Agent-Skills-Spezifikation. Plattformabhängige Erweiterungen können sinnvoll sein, sollten aber klar von allgemein gültigen Verfahren getrennt bleiben. Der tatsächliche Lizenzumfang mitgelieferter Skripte, Dokumente und Bibliotheken ist ebenfalls Bestandteil der Portabilitätsprüfung.

## Technische Diagnose und Entscheidung

**Abnahmetest: Ein Skill soll unter zwei Betriebssystemen funktionieren.** Identifiziere zunächst plattformspezifische Annahmen wie Pfadtrennzeichen, Shellsyntax und verfügbare Programme. Prüfe Referenzdateien mit relativem Pfad vom Skill-Verzeichnis aus, statt ein persönliches Arbeitsverzeichnis vorauszusetzen. Skripte benötigen dokumentierte Interpreter- und Bibliotheksversionen. Wenn ein Host einen anderen Toolnamen verwendet, sollte ein Adapter die semantisch gleiche Operation bereitstellen. Ein portabler Skill darf nicht plötzlich einen erweiterten Shell-Zugriff benötigen, nur weil das bevorzugte Werkzeug fehlt. Führe dieselben positiven und negativen Testfälle in beiden Umgebungen aus. Dokumentiere bewusst nicht unterstützte Varianten. Portabilität bedeutet damit ein überprüfbares Verhalten unter definierten Voraussetzungen, nicht die Garantie, dass jede denkbare Installation ohne Anpassung funktioniert.

## Verständnisfrage mit Musterlösung

Ist ein übertragbarer Skill automatisch funktional identisch? Lösung: nein, Aktivierung und Tool-Verfügbarkeit können abweichen.

## Vertiefungsaufgabe

Halte die kanonische SKILL.md getrennt von Host-Konfigurationen; prüfe die Pfade gegen die installierte Version.

[Kapitelübersicht und Quellen](README.md)
