# 11.1 Tokenoptimierung

## Technische Grundlagen und Funktionsweise

Tokenoptimierung reduziert unnötigen Kontext, nicht notwendige Information. Prefix Caching kann bei identischem Präfix Berechnung sparen, während Retrieval und Compaction die Eingabelänge verändern. Ausgabegrenzen verhindern unkontrollierte Generierung.

## Durchgerechnetes oder praktisches Beispiel

Eine Anfrage enthält 10000 Tokens, davon 6000 wiederverwendbare Regeln und Dokumente. Bei unterstütztem Prefix Cache kann wiederholter Prefill günstiger werden; bei gekürztem Kontext sinkt zusätzlich die Sequenzlänge.

## Architekturentscheidungen, Grenzen und Risiken

Caching spart je nach Provider nicht sämtliche Kosten; veränderte Präfixe können Cache-Treffer verhindern.

## Technische Vertiefung

### Kontextkosten und Cache-Wiederverwendung

Tokenoptimierung beginnt mit Messung. Ein Agent überträgt bei mehreren Modellaufrufen möglicherweise große Teile des bisherigen Kontexts erneut. Bei zehn Aufrufen, deren Input von 3000 auf 12000 Tokens in Schritten von 1000 anwächst, ergeben sich insgesamt 75000 Eingabetokens. Das sind nicht nur die 12000 Tokens des letzten Requests. Provider können für wiederverwendbare Prefixe Cache-Mechanismen anbieten; deren Bedingungen und Preise unterscheiden sich. Eine stabile Reihenfolge unveränderlicher Anweisungen kann die Prefix-Wiederverwendung unterstützen, während wechselnde Zeitstempel am Anfang des Prompts sie erschweren können.

Die größte Einsparung entsteht häufig durch gezielte Tool-Ausgaben. Eine Suchfunktion sollte relevante Fundstellen liefern, statt eine vollständige Logdatei in den Kontext zu kopieren. Ein umfangreiches Ergebnis bleibt als Artefakt verfügbar. Der Agent kann zusätzliche Bereiche abrufen, wenn sie benötigt werden. Strukturiertes Task-Memory verringert die Notwendigkeit, lange Dialoge wiederholt zu übertragen. Zusammenfassungen sind dabei nicht automatisch kostenlos, da auch ihre Erstellung Inferenz benötigt.

### Praktische Optimierungsreihenfolge

Miss zunächst Tokens pro Aufruf, Wiederholungen und Erfolg pro Task. Entferne redundante Dokumente und übermäßig große Tool-Antworten. Optimiere danach die Reihenfolge stabiler Promptteile und die Kontextauswahl. Erst zuletzt lohnt es sich, einzelne Formulierungen auf wenige Tokens zu kürzen. Sicherheitsrelevante Regeln und unverzichtbare fachliche Belege dürfen nicht aus Kostengründen entfallen. Vergleiche die Ergebnisse vor und nach jeder Änderung anhand derselben Aufgaben. Eine niedrige Tokenzahl ist kein eigenständiger Qualitätsindikator: Fehlende Informationen können mehr Retries und menschliche Nacharbeit verursachen.

## Technische Diagnose und Entscheidung

**Diagnose: Ein Agent verbraucht trotz kurzer Antworten sehr viele Tokens.** Analysiere die Eingabemengen jedes einzelnen Modellaufrufs. Häufig wachsen Gesprächshistorie, Suchergebnisse und Tool-Schemata wesentlich stärker als die sichtbare Abschlussantwort. Identifiziere die größten Segmente und prüfe, ob sie wirklich erneut benötigt werden. Eine lange Datei kann durch relevante Ausschnitte mit stabilen Referenzen ersetzt werden. Ein unveränderlicher Promptprefix kann bei unterstützten Providern von Caching profitieren. Prüfe allerdings die tatsächlichen Nutzungsmetadaten, bevor daraus eine Kosteneinsparung abgeleitet wird. Eine zu aggressive Kontextreduktion kann zusätzliche Tool-Aufrufe auslösen. Vergleiche deshalb Gesamtkosten und Akzeptanzrate auf denselben Aufgaben. Als Optimierungskriterium eignet sich der Aufwand pro fachlich erfolgreichem Ergebnis besser als die bloße Anzahl generierter Tokens.

## Verständnisfrage mit Musterlösung

Warum ist Prefix Cache kein Langzeitgedächtnis? Lösung: er optimiert bereits vorhandene Eingaben und erzeugt keine neuen abrufbaren Fakten.

## Vertiefungsaufgabe

Miss Input- und Outputtokens vor und nach einer Änderung bei unverändertem Testdatensatz.

[Kapitelübersicht und Quellen](README.md)
