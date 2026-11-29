# 1.4 Reasoning

## Technische Grundlagen und Funktionsweise

Reasoning bezeichnet hier Modelle oder Inferenzverfahren, die zusätzliche Rechenschritte für komplexe Aufgaben nutzen. Nachtraining kann das Verhalten bei mehrstufigen Aufgaben verbessern; Test-Time Compute kann zusätzliche Kandidaten, Prüfungen oder modellinterne Verarbeitung umfassen. Nicht jede lange Ausgabe ist ein Beleg für bessere Problemlösung.

## Durchgerechnetes oder praktisches Beispiel

Für eine SQL-Abfrage kann ein Modell zunächst einen Entwurf erstellen, danach anhand des Schemas prüfen und schließlich eine Testdatenbank abfragen. Die extern überprüfbaren Zwischenergebnisse sind hilfreicher als die bloße Behauptung, gründlich nachgedacht zu haben.

## Architekturentscheidungen, Grenzen und Risiken

Mehr Rechenbudget erhöht Latenz und Kosten; einfache Klassifikationen benötigen oft kein aufwendiges Reasoning. Interne Gedankengänge sind keine verlässliche Auditspur.

## Technische Vertiefung

### Reasoning als Systemfähigkeit

Eine schwierige Aufgabe erfordert häufig Zwischenergebnisse, die nicht allein aus dem ursprünglichen Text ersichtlich sind. Bei einer Fehleranalyse müssen beispielsweise relevante Quellcodedateien identifiziert, Hypothesen gebildet und Tests ausgeführt werden. Ein Reasoning-Modell kann zusätzliche interne Rechenarbeit aufwenden; ein Agentensystem kann alternativ mehrere externe Modellaufrufe und überprüfbare Werkzeuge kombinieren. Diese Verfahren sind nicht identisch: Interne Verarbeitung eines Modells ist für die Anwendung meist nicht vollständig beobachtbar, während ein dokumentierter Testprozess ein extern prüfbares Artefakt erzeugt.

Ein einfaches Verfahren besteht aus Entwurf, deterministischer Validierung und begrenzter Korrektur. Für eine Rechnung lässt der Host den Modellvorschlag in einem Rechner überprüfen. Bei einem strukturierten Datenobjekt prüft ein Schema die Form, zusätzliche Fachregeln prüfen den Inhalt. Selbstkritik durch dasselbe Modell kann nützlich sein, liefert jedoch keinen unabhängigen Beweis: Fehler können in beiden Aufrufen gleich sein. Mehrheitsentscheidungen mehrerer Kandidaten helfen vor allem dann, wenn Fehler ausreichend unabhängig sind; systematische Missverständnisse bleiben bestehen.

### Experiment und Trade-off

Wähle zehn Aufgaben mit objektivem Ergebnis, beispielsweise kleine Algorithmusprobleme. Vergleiche einen Direktaufruf, einen Aufruf mit größerem Reasoning-Budget und eine Variante mit externem Test und einem Korrekturversuch. Erhebe Passrate, Gesamtzeit und Kosten pro erfolgreich gelöster Aufgabe. Ein System, das eine teure Rechnung bei jeder trivialen Klassifikation ausführt, ist ineffizient. Umgekehrt kann ein günstiges Modell mit vielen fehlgeschlagenen Versuchen teurer sein. Begrenze Iterationen und protokolliere ausschließlich überprüfbare Entscheidungen, Werkzeuge, Ergebnisse und Statuswerte. Ein ausführlicher innerer Gedankengang ist weder notwendig noch eine zuverlässige Auditspur.

## Technische Diagnose und Entscheidung

**Diagnose: Ein stärkeres Reasoning-Profil liefert schlechtere Ergebnisse.** Prüfe, ob die Aufgabe wirklich von zusätzlicher Rechenarbeit profitiert. Ein Modell kann bei einer eindeutig beantwortbaren Frage überflüssige Annahmen entwickeln. Bei fehlenden Fakten hilft mehr Reasoning ebenfalls nicht zuverlässig. Vergleiche verschiedene Budgets mit identischen Aufgaben und unabhängigen Sollwerten. Wenn ein Werkzeug eine Entscheidung vollständig deterministisch treffen kann, ist eine direkte Implementierung oft vorzuziehen. Bei komplizierten Aufgaben kann ein Modell mehrere Lösungsvorschläge liefern, die anschließend anhand von Tests geprüft werden. Die geeignete Alternative ist also nicht nur ein anderes Modell, sondern auch eine andere Aufgabenteilung zwischen Modell und Programm. Erfasse die akzeptierten Ergebnisse sowie die dafür benötigte Gesamtzeit, nicht nur die sichtbare Antwortlänge.

## Verständnisfrage mit Musterlösung

Definiere einen überprüfbaren Test für eine Berechnung. Lösung: bekannte Eingaben mit unabhängig berechnetem Sollwert verwenden.

## Vertiefungsaufgabe

Vergleiche einfache Extraktion mit komplexer Fehlersuche; bewerte korrekte Ergebnisse und Laufzeit statt sichtbarer Gedankenschritte.

[Kapitelübersicht und Quellen](README.md)
