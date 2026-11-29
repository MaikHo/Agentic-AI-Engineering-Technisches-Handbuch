# 5.3 Commands

## Technische Grundlagen und Funktionsweise

Commands bilden benannte Einstiegspunkte für häufige Aufgaben. Ein Host kann Parameter in Prompt-Vorlagen einsetzen oder echte deterministische Funktionen ausführen. Diese beiden Varianten sind semantisch verschieden.

## Durchgerechnetes oder praktisches Beispiel

`/review src` könnte eine Analyseanweisung mit Pfad erzeugen. Ein Shell-Command dagegen könnte einen konkreten Linterprozess starten. Eingaben müssen in beiden Fällen validiert werden.

## Architekturentscheidungen, Grenzen und Risiken

Ungeprüfte Template-Interpolation kann Prompt Injection oder Command Injection verursachen.

## Technische Vertiefung

### Benutzerkommando und Ausführungspfad

Ein Slash-Command ist häufig eine Abkürzung für einen wiederkehrenden Arbeitsauftrag. Der Host erkennt den Namen, verarbeitet die Argumente und erzeugt daraus beispielsweise eine Prompt-Vorlage. Andere Commands führen einen fest definierten Workflow oder eine Host-Funktion aus. Für den Benutzer sehen beide ähnlich aus; hinsichtlich Vorhersagbarkeit und Sicherheitsprüfung sind sie jedoch verschieden. Ein `/review` mit Modellanalyse kann bei identischer Eingabe unterschiedliche Befunde erzeugen. Ein `/test` mit einem exakt festgelegten Prozessstart sollte bei gleicher Umgebung reproduzierbar sein.

Parameter sollten nach einem dokumentierten Schema geparst werden. Ein optionaler Branchname, ein Pfad oder eine Task-ID wird als Datenwert behandelt, nicht als weiterer unkontrollierter Anweisungstext. Wenn ein Command einen Prozess aufruft, verwende getrennte Argumente statt einer zusammengesetzten Shell-Zeichenfolge. Für reine Prompt-Commands bleibt trotzdem das Risiko, dass ungewöhnliche Eingaben das Modell verwirren. Die Host-Policy muss unabhängig davon bestehen bleiben.

### Beispielkonzept

`/inspect-commit <sha>` akzeptiert ausschließlich eine gültige Commit-Referenz im aktuellen Repository. Der Host löst sie auf eine feste Commit-ID auf und übergibt den Diff als Beleg an das Modell. Das Ergebnis enthält Befunde und keine Dateiänderungen. Ein zweites Kommando `/apply-fix <task-id>` besitzt einen getrennten Änderungsvertrag und benötigt die passende Autorisierung. So werden Analyse und Mutation nicht versehentlich vermischt.

Commands sollten kurz dokumentieren, ob sie nur Kontext hinzufügen, einen Agenten starten oder tatsächlich Prozesse ausführen. Versionsabhängige Dateiformate und Namensregeln sind der Host-Dokumentation zu entnehmen. Referenz: [Qwen Code Commands](https://qwenlm.github.io/qwen-code-docs/en/users/features/commands/).

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Ein Kommando wird häufig mit unterschiedlichen Parametern verwendet.** Definiere eine feste Argumentgrammatik und klare Fehlerfälle. Wenn beispielsweise ein Commit analysiert werden soll, muss die Commit-Referenz im aktuellen Repository aufgelöst werden, bevor Daten an ein Modell gelangen. Eine Template-Variable ist keine sichere Prozessargumentliste. Falls die Aufgabe nur aus deterministischen Operationen besteht, ist ein gewöhnliches CLI-Programm möglicherweise geeigneter als ein Agenten-Command. Der Agent kann dessen Ausgabe anschließend erklären. Eine interaktive Freigabe sollte den tatsächlichen Effekt des Kommandos darstellen, nicht nur den Namen. Dokumentiere, ob das Kommando einen Prompt erzeugt, einen Workflow startet oder direkt ein Werkzeug ausführt. So können Benutzer und Entwickler die Auswirkungen vor der Ausführung korrekt einschätzen.

## Verständnisfrage mit Musterlösung

Ein Pfad enthält Leerzeichen und Semikolon. Lösung: als separates Prozessargument übergeben, nicht in einen Shell-String konkatenieren.

## Vertiefungsaufgabe

Entwirf einen review-Befehl, der einen Commit identifiziert und niemals ungefragt Änderungen vornimmt.

[Kapitelübersicht und Quellen](README.md)
