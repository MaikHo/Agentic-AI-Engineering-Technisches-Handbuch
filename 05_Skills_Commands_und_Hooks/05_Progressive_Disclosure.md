# 5.5 Progressive Disclosure

## Technische Grundlagen und Funktionsweise

Progressive Disclosure lädt Wissen gestaffelt: zunächst kompakte Metadaten, anschließend die passende Anleitung und bei Bedarf Detailreferenzen. So wird nicht jeder verfügbare Skill vollständig in jede Anfrage eingefügt.

## Durchgerechnetes oder praktisches Beispiel

40 Skills mit je 1500 Tokens würden 60000 Tokens kosten. Mit je 50 Tokens Metadaten und zwei geladenen Skills sind es näherungsweise 5000 Tokens.

## Architekturentscheidungen, Grenzen und Risiken

Zu knappe Metadaten erschweren Auswahl; zu tief verschachtelte Referenzen verursachen zusätzliche Aufrufe.

## Technische Vertiefung

### Progressive Disclosure als Informationsarchitektur

Progressive Disclosure bedeutet, zunächst nur die zur Auswahl nötigen Informationen bereitzustellen und weitere Details nach Bedarf zu laden. Ein Skill-Katalog kann beispielsweise aus Namen und kurzen Beschreibungen bestehen. Nach Auswahl wird die eigentliche Arbeitsanweisung geladen; spezielle Referenzen folgen erst, wenn eine Teilaufgabe sie benötigt. Diese Staffelung reduziert Kontextlast, ohne spezialisiertes Wissen vollständig zu entfernen.

Der Nutzen hängt von der Granularität ab. Ein einziger Skill mit mehreren Tausend Zeilen führt nach Aktivierung wieder zu einem sehr großen Kontext. Hunderte winzige Skills erzeugen dagegen einen umfangreichen Katalog und schwierige Auswahlentscheidungen. Sinnvolle Grenzen orientieren sich an kohärenten Aufgaben: Ein Skill für die technische Dokumentation kann getrennte Referenzen zu API-Verträgen, Datenmodellen und Deployment enthalten. Die Haupteinstiegsdatei beschreibt, wann welche Referenz gelesen wird.

### Kostenmodell

Angenommen, zwanzig Skills benötigen jeweils 1500 Tokens Volltext und 80 Tokens Metadaten. Vollständiges Laden belegt 30000 Tokens. Ein Katalog belegt zunächst 1600 Tokens; bei Auswahl von zwei Skills kommen idealisiert 3000 hinzu. Die Differenz ist erheblich. Tatsächliche Host-Prompts, Referenzen und Abrufoperationen können zusätzliche Kosten verursachen. Auch Fehlauswahl und wiederholtes Laden zählen in die Bewertung.

Teste, ob der Agent eine notwendige Referenz tatsächlich lädt und ihre Regeln korrekt verwendet. Eine fachliche Anforderung, die niemals entdeckt wird, ist ebenso problematisch wie übermäßiger Kontext. Sicherheitsregeln, deren Einhaltung für jeden Aufruf notwendig ist, gehören nicht in einen optional aktivierten Skill. Sie müssen grundsätzlich verfügbar oder außerhalb des Modells durchgesetzt sein.

## Technische Diagnose und Entscheidung

**Diagnose: Ein Katalog wächst, obwohl nur wenige Skills verwendet werden.** Miss die Tokenzahl des tatsächlich geladenen Katalogs und die Häufigkeit jeder Aktivierung. Selten benötigte Spezialverfahren können in hierarchische Bereiche oder separate Pakete ausgelagert werden, sofern der Host dies unterstützt. Eine Beschreibung sollte ausreichend sein, um die passende Fähigkeit zu erkennen, ohne bereits das vollständige Verfahren zu enthalten. Prüfe bei Aufgaben, die mehrere Skills benötigen, ob deren Referenzen doppelt geladen werden. Ein gemeinsamer, gezielt abrufbarer Wissensabschnitt kann redundante Texte reduzieren. Die Alternative zur automatischen Auswahl ist ein expliziter Aufruf durch den Benutzer oder durch einen Workflow. Bewerte dabei Auswahlqualität, zusätzlicher Kontextbedarf und Bedienaufwand gemeinsam. Mehr verfügbare Fähigkeiten sind nicht automatisch ein besseres System.

## Verständnisfrage mit Musterlösung

Wie groß ist die Einsparung im Beispiel? Lösung: 55000 Tokens, ohne weiteren Overhead.

## Vertiefungsaufgabe

Halte Sicherheitsregeln dauerhaft aktiv, lade Formatbeispiele und lange Referenzen erst bei entsprechender Aufgabe.

[Kapitelübersicht und Quellen](README.md)
