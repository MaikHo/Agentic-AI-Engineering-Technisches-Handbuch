# 6.4 Shell

## Technische Grundlagen und Funktionsweise

Shell-Tools ermöglichen Prozessausführung, Dateisystemoperationen und Diagnose. Sicherer als eine frei interpolierte Shell-Zeile ist die direkte Ausführung eines Programms mit separater Argumentliste. Beschränke Arbeitsverzeichnis, Umgebung, Laufzeit und Ausgabemenge.

## Durchgerechnetes oder praktisches Beispiel

In .NET nutzt `ProcessStartInfo.ArgumentList` getrennte Argumente, `UseShellExecute=false` und umgeleitete Streams. Lies stdout und stderr parallel, um Pipe-Deadlocks zu vermeiden.

## Architekturentscheidungen, Grenzen und Risiken

Auch erlaubte Programme können unerwünschte Nebenwirkungen haben. Git-Hooks, Buildskripte und Interpreter benötigen zusätzliche Isolation.

## Technische Vertiefung

### Shell, Prozess und Betriebssystem unterscheiden

Eine Shell interpretiert Zeichenfolgen als Befehle, Variablen, Pipelines und Umleitungen. Ein direkter Prozessstart mit getrennten Argumenten vermeidet viele dieser Interpretationsschritte. Wenn ein Modell beispielsweise einen Dateinamen als Argument für ein Suchprogramm liefert, ist die Verwendung einer Argumentliste sicherer als das Zusammenbauen eines Shell-Strings. Trotzdem bleiben die Semantik des Programms und seine Zugriffsrechte relevant: Ein Argument kann selbst eine Option darstellen oder auf einen gefährlichen Pfad verweisen.

Ein allgemeines Shell-Tool ist sehr flexibel, weil viele Entwicklungswerkzeuge bereits als Kommandozeilenprogramme existieren. Die Kontrolle ist jedoch schwieriger als bei einem eng definierten Tool. Ein Agent kann über erlaubte Programme andere Programme starten, Konfigurationsdateien laden oder Netzwerkzugriffe auslösen. Eine einfache Liste erlaubter Befehlsnamen bildet diese indirekten Wirkungen nicht vollständig ab. Deshalb müssen Betriebssystemisolation, Dateisystemgrenzen und Netzregeln den tatsächlichen Effekt begrenzen.

### Laufzeitmanagement

Ein Prozessrunner verwendet ein festgelegtes Arbeitsverzeichnis, eine minimale Umgebung, ein Zeitlimit und getrennte Standardausgabe/Fehlerausgabe. Die Ausgabe wird gestreamt oder auf eine maximale Größe begrenzt; große Logs bleiben als Artefakt abrufbar. Der Exitcode ist unabhängig vom Meldungstext zu erfassen. Bei Abbruch muss gegebenenfalls der Prozessbaum beendet und der Zustand des Arbeitsverzeichnisses geprüft werden. Ein Shell-Timeout macht bereits durchgeführte Dateiänderungen nicht rückgängig.

**Test:** Starte ein harmloses Programm mit einem Dateinamen, der Leerzeichen und Shell-Metazeichen enthält. Prüfe, dass nur dieses Argument ankommt und kein zusätzlicher Prozess gestartet wird. Teste außerdem große Ausgaben, Hänger und den Zugriff auf einen nicht freigegebenen Pfad.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Allgemeines Shell-Tool oder spezialisierte Prozessfunktion?** Für ein Tool, das nur Tests ausführen soll, kann der Host das zugelassene Programm, Arbeitsverzeichnis und Argumentformat festlegen. Dadurch ist der Vertrag enger als bei einer beliebigen Shell-Zeichenfolge. Allerdings können auch Test- und Buildprogramme fremden Projektcode ausführen, weshalb die Sandbox weiterhin notwendig ist. Für explorative Entwicklungsarbeit ist ein allgemeiner Shell-Zugang flexibler, benötigt aber stärkere Isolation und Freigaberegeln. Ein Prozessrunner sollte Standardausgabe und Standardfehler gleichzeitig lesen, damit volle Puffer nicht zu einem Deadlock führen. Begrenze Ausgabemenge und Prozessdauer. Führe einen Test mit einem absichtlich großen Log und einem harmlosen lang laufenden Prozess aus. Der Host muss beide Fälle ohne unkontrollierten Ressourcenverbrauch behandeln.

## Verständnisfrage mit Musterlösung

Ist eine Allowlist für `bash` mit beliebigen Argumenten eng? Lösung: nein, der Interpreter ermöglicht nahezu beliebige Befehle.

## Vertiefungsaufgabe

Nutze einen erlaubten Build-Befehl ohne Shell-Interpolation; übergib Argumente einzeln und begrenze stdout/stderr.

[Kapitelübersicht und Quellen](README.md)
