# 6.5 Datenbanken

## Technische Grundlagen und Funktionsweise

Datenbanktools sollten fachliche Abfragen oder parametrisiertes SQL bereitstellen. Ein read-only Benutzer beschränkt Schreibrechte, verhindert aber weder unerlaubtes Lesen noch ressourcenintensive Abfragen. Timeouts und Zeilenlimits schützen Verfügbarkeit.

## Durchgerechnetes oder praktisches Beispiel

Ein Tool akzeptiert eine Artikel-ID und führt `SELECT quantity FROM inventory WHERE id = @id` aus. Der Parameter wird über den DB-Treiber gebunden, nicht per Stringersetzung.

## Architekturentscheidungen, Grenzen und Risiken

Freie SQL-Generierung ist flexibel, aber schwierig sicher einzugrenzen. Views, feste Queries oder kontrollierte AST-Prüfung reduzieren Risiken.

## Technische Vertiefung

### Zugriff auf Datenbankwissen und Geschäftsdaten

Ein Agent kann über fest definierte Datenbankoperationen oder über ein flexibles SQL-Tool auf Daten zugreifen. Ein Domänen-Tool wie `get_customer_balance` bietet eine engere Schnittstelle und kann Fachregeln zentral durchsetzen. Ein SQL-Tool ist für explorative Analysen flexibler, stellt aber eine wesentlich größere Angriffs- und Fehlerfläche dar. Auch reine Leseabfragen können vertrauliche Daten offenlegen, erhebliche Ressourcen beanspruchen oder durch spezielle Funktionen unerwartete Seiteneffekte verursachen. Eine textuelle Prüfung auf das Wort SELECT reicht daher nicht aus.

Ein sicheres Design verwendet eine getrennte Datenbankidentität mit minimalen Berechtigungen, geeigneten Views und serverseitigen Zeitlimits. Parameter werden über vorbereitete Statements oder parametrisierte Befehle übergeben. Für dynamische Tabellennamen oder Sortierspalten braucht man eine Allowlist, weil solche Bezeichner nicht überall als normale SQL-Parameter gebunden werden können. Mandantenfilter müssen durch die Anwendung oder Datenbank garantiert werden, nicht durch den Prompt.

### Semantische Korrektheit

Das technische Schema erklärt Datentypen, Schlüssel und Beziehungen. Es erklärt nicht zwingend die fachliche Bedeutung jeder Kennzahl. Ein Agent, der Umsätze summiert, muss beispielsweise wissen, ob Stornos, Steuern oder verschiedene Währungen berücksichtigt werden. Domain Knowledge sollte versioniert und mit dem Schema verknüpft sein. Für eine Kennzahl sind konkrete Testdaten mit einem unabhängig berechneten Sollwert besonders hilfreich.

Begrenze Ergebniszeilen und Spalten, speichere keine vollständigen sensiblen Resultsets in Chatlogs und gib dem Modell nur notwendige Ausschnitte. Bei einer explorativen Anfrage kann der Host zunächst den Query-Plan oder eine sichere Stichprobe prüfen. Eine Lesekopie schützt die Integrität des Originals, nicht automatisch die Vertraulichkeit der kopierten Daten.

## Technische Diagnose und Entscheidung

**Diagnose: Eine SQL-Antwort ist syntaktisch korrekt, liefert aber falsche Kennzahlen.** Vergleiche die Abfrage mit dem fachlichen Datenmodell. Ein Join auf eine Eins-zu-viele-Beziehung kann Zeilen vervielfachen und damit Summen verfälschen. Ein Nullwert kann „unbekannt“ statt null im mathematischen Sinn bedeuten. Ein Zeitfilter kann sich auf Erstellungsdatum oder fachliches Ereignisdatum beziehen. Diese Unterschiede lassen sich nicht aus jedem Spaltennamen zuverlässig ableiten. Erstelle kleine Referenzdatensätze, die genau solche Fälle enthalten, und berechne das erwartete Ergebnis unabhängig. Parametrisierte Abfragen schützen nicht gegen fachliche Fehlinterpretationen. Bei wiederkehrenden Kennzahlen ist ein getesteter Domänendienst häufig zuverlässiger als jedes Mal neu generiertes SQL. Für explorative Fragen muss die Anwendung Unsicherheit und die verwendeten Annahmen kenntlich machen.

## Verständnisfrage mit Musterlösung

Warum reicht ein SELECT-Filter nicht? Lösung: Funktionen, Unterabfragen und aufwendige Abfragen können trotzdem problematisch sein.

## Vertiefungsaufgabe

Erstelle eine gezielte Abfrage für Auftragsstatus anhand ID statt beliebiger SQL-Ausführung.

[Kapitelübersicht und Quellen](README.md)
