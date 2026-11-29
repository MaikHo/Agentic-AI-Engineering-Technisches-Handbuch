# 4.6 Abbruchbedingungen

## Technische Grundlagen und Funktionsweise

Abbruchbedingungen begrenzen Agenten nach Iterationen, Zeit, Kosten, Fehleranzahl und Zielerreichung. Zusätzlich ist Cancellation über den gesamten Stack nötig, damit auch laufende Tools kontrolliert enden.

## Durchgerechnetes oder praktisches Beispiel

Ein Auftrag hat 15 Schritte, 5 Minuten und 20000 Tokens Budget. Der Controller prüft vor jedem Modell- und Tool-Aufruf, ob das verbleibende Budget ausreicht.

## Architekturentscheidungen, Grenzen und Risiken

Ein Timeout beweist nicht, dass eine externe Nebenwirkung ausblieb. Der Status kann unbekannt sein und muss über eine Abfrage geklärt werden.

## Technische Vertiefung

### Abbruchbedingungen als Laufzeitgarantie

Ein Modell kann einen Auftrag als abgeschlossen betrachten, obwohl die Akzeptanzkriterien nicht erfüllt sind. Umgekehrt kann es weiter nach Verbesserungen suchen, obwohl ein akzeptiertes Ergebnis vorliegt. Deshalb besitzt der Host eine unabhängige Abschlusslogik. Erfolg bedeutet, dass die definierten Prüfungen bestanden sind. Ein gestoppter Lauf mit teilweise bearbeiteten Aufgaben ist kein Erfolg, kann aber nützliche Artefakte enthalten. Unterscheide mindestens `Succeeded`, `Failed`, `Cancelled`, `BudgetExceeded` und `NeedsInput`.

Zeitlimits müssen über den gesamten Aufrufpfad propagiert werden. Ein `CancellationToken` in C# beendet nicht automatisch einen bereits gestarteten Betriebssystemprozess oder eine externe Remote-Aktion. Der Runner muss den Abbruch des zugrunde liegenden Requests beziehungsweise Prozesses unterstützen und den tatsächlichen Status feststellen. Bei nicht abbrechbaren Aktionen ist das Ergebnis zunächst als unklar zu behandeln. Ein wiederholter Schreibzugriff kann sonst einen Seiteneffekt doppelt auslösen.

### Schleifenerkennung

Identische Tool-Aufrufe lassen sich anhand normalisierter Argumente und Ergebnisstatus erkennen. Gleichartige Aufrufe können allerdings legitim sein, wenn sich der Zustand verändert hat. Speichere deshalb auch relevante Versions- oder Fortschrittsmerkmale. Wenn ein Agent dreimal denselben Test ohne Codeänderung mit identischem Ergebnis ausführt, ist ein Stopp oder eine Eskalation sinnvoll. Wenn sich der Code geändert hat, ist eine erneute Ausführung dagegen gerade erwünscht.

**Abnahmetest:** Simuliere Timeout, Benutzerabbruch, dauerhaft fehlerhaftes Tool und vorzeitigen Abschlussvorschlag. Für jeden Fall muss ein klarer Endzustand gespeichert werden. Ein Wiederanlauf darf nur erfolgen, wenn Budget, Autorisierung und Task-Zustand erneut geprüft wurden.

## Technische Diagnose und Entscheidung

**Diagnose: Ein abgebrochener Task läuft extern weiter.** Unterscheide den Status des Modellrequests vom Status der Tool-Ausführung. Ein abgebrochener HTTP-Request kann einen bereits gestarteten Backend-Job nicht automatisch stoppen. Der Host benötigt gegebenenfalls eine externe Job-ID und eine Status- oder Abbruchoperation. Wenn der Zustand unbekannt bleibt, darf der Task nicht unkontrolliert erneut gestartet werden. Speichere einen eindeutigen Zwischenstatus und prüfe die tatsächlichen Auswirkungen. Bei lokalen Prozessen muss der Runner auch gestartete Kindprozesse berücksichtigen. Teste Abbruch zu verschiedenen Zeitpunkten, nicht nur unmittelbar vor Beginn einer Aktion. Dokumentiere bei jedem Werkzeug, ob es abbrechbar, idempotent oder kompensierbar ist. Diese Eigenschaften bestimmen, wie ein Agent nach einem Fehler fortfahren darf.

## Verständnisfrage mit Musterlösung

Ein HTTP-POST läuft in einen Timeout. Lösung: nicht blind erneut senden; Idempotency-Key oder Statusabfrage nutzen.

## Vertiefungsaufgabe

Simuliere ein Modell, das immer denselben Toolaufruf erzeugt; erwarte einen Budgetabbruch und einen nachvollziehbaren Status.

[Kapitelübersicht und Quellen](README.md)
