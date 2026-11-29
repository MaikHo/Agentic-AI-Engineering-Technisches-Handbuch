# 5.1 Skills

## Technische Grundlagen und Funktionsweise

Skills bündeln wiederverwendbares Fachwissen, Anweisungen und optionale Ressourcen. Bei dateibasierten Formaten dient SKILL.md häufig als Einstieg mit Metadaten. Ein Skill ist kein unabhängiger Agent und verleiht keine zusätzlichen Rechte.

## Durchgerechnetes oder praktisches Beispiel

Ein CSV-Prüfskill beschreibt Zeichencodierung, Pflichtspalten, Fehlerausgabe und einen reproduzierbaren Test. Referenzdateien enthalten Beispiele für gültige und ungültige Datensätze.

## Architekturentscheidungen, Grenzen und Risiken

Ein umfangreicher Skill kann Kontext belasten; ausführbare Hilfsskripte müssen wie gewöhnlicher Code geprüft werden.

## Technische Vertiefung

### Skills als paketiertes Verfahrenswissen

Ein Skill bündelt Anweisungen und gegebenenfalls Referenzen, Skripte oder Vorlagen für eine wiederkehrende Aufgabe. Anders als ein ständig vollständig eingebundener Systemprompt kann ein Skill bedarfsweise geladen werden. Das ist besonders bei spezialisiertem Fachwissen sinnvoll: Ein Agent braucht eine Anleitung zur PDF-Verarbeitung nicht bei jeder Quellcodeanalyse. Ein Skill kann beschreiben, wann eine Methode anzuwenden ist, welche Eingaben erwartet werden und wie Ergebnisse kontrolliert werden. Er ist jedoch kein Ausführungsrecht und kein Ersatz für ein getestetes Werkzeug.

Eine verbreitete Struktur ist ein Ordner mit `SKILL.md`, dessen YAML-Frontmatter Namen und Beschreibung enthält. Ergänzende Dateien können nach Bedarf referenziert werden. Das konkrete Discovery-Verhalten, zulässige Speicherorte und zusätzliche Metadaten sind vom Host abhängig. Eine portable Beschreibung sollte sich auf Aufgabenlogik und Ein-/Ausgabeverträge beschränken; clientspezifische Toolnamen gehören möglichst in getrennte Integrationsadapter.

### Beispiel: strukturierter Review-Skill

Ein Review-Skill legt fest, dass zunächst der Änderungsumfang und die Anforderungen ermittelt werden, danach der Diff auf Fehler und Sicherheitsprobleme geprüft und zum Schluss jeder Befund mit einer Fundstelle ausgegeben wird. Ein externer Test überprüft, ob dabei unaufgefordert Dateien verändert werden. Referenzmaterial kann spezielle Regeln für SQL, HTTP oder C# enthalten. Diese Regeln werden nur geladen, wenn der jeweilige Bereich betroffen ist.

**Wartung:** Versioniere Skills gemeinsam mit ihren Tests und prüfe den Inhalt wie Quellcode. Enthaltene Skripte können Seiteneffekte auslösen. Für fremde Skill-Pakete gelten dieselben Supply-Chain-Risiken wie für andere ausführbare Erweiterungen. Quelle: [Agent Skills Specification](https://agentskills.io/specification).

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Skill oder Tool?** Ein Skill kann erklären, wie ein Review durchzuführen ist, welche Dateien relevant sind und wie Befunde formuliert werden. Ein Tool kann dagegen einen statischen Analyzer ausführen und dessen strukturierte Ergebnisse liefern. Wenn eine Teilaufgabe vollständig deterministisch implementierbar ist, sollte sie nicht ausschließlich in einer textuellen Anweisung beschrieben werden. Ein Skill kann beide Ansätze verbinden, indem er den richtigen Zeitpunkt für ein vorhandenes Werkzeug beschreibt. Teste die fachliche Anleitung getrennt von der ausführbaren Komponente. Ein erfolgreich geladenes Dokument beweist noch nicht, dass die nachgelagerte Funktion korrekt arbeitet. Bei einer Änderung des Tool-Vertrags müssen abhängige Skills gegebenenfalls angepasst werden; versionierte Referenzen helfen, solche Inkompatibilitäten frühzeitig zu erkennen.

## Verständnisfrage mit Musterlösung

Wann ist ein Skill statt eines Tools geeignet? Lösung: für wiederverwendbare Anleitung; deterministische Berechnung gehört in ein Tool.

## Vertiefungsaufgabe

Erstelle einen Review-Skill mit klaren Ein- und Ausgaben und einem negativen Aktivierungstest.

[Kapitelübersicht und Quellen](README.md)
