# 12.5 Langzeitaufgaben

## Technische Grundlagen und Funktionsweise

Langzeitaufgaben benötigen persistente Ziele, Fortschritt und Wiederaufnahme unabhängig vom Kontextfenster. Ein Scheduler startet begrenzte Arbeitseinheiten; der nächste Modellaufruf erhält den relevanten Zustand und bei Bedarf Originalartefakte.

## Durchgerechnetes oder praktisches Beispiel

Ein Import von 1000 Dateien speichert pro Datei Hash, Status und Ergebnis. Nach Absturz werden nur offene oder geänderte Dateien bearbeitet. Jeder Batch erhält ein eigenes Budget.

## Architekturentscheidungen, Grenzen und Risiken

Große Zusammenfassungen können mit der Zeit driften. Externe Nachweise, klare Abbruchbedingungen und regelmäßige Gates verhindern unkontrollierten Fortschritt.

## Technische Vertiefung

### Langzeitfähigkeit durch externe Zustände

Ein Agent kann über viele Stunden arbeiten, ohne dass sämtliche Modellaufrufe denselben unveränderten Chatkontext verwenden müssen. Die dauerhafte Einheit ist der Auftrag mit seinen Tasks und Artefakten. Jeder einzelne Modellaufruf erhält nur einen begrenzten Ausschnitt des relevanten Arbeitszustands. Der Scheduler startet neue Arbeitseinheiten, nachdem Voraussetzungen und Budget geprüft wurden. Ein Lauf kann pausieren, auf Freigaben warten oder nach einem Neustart fortgesetzt werden. Dadurch wird die Aufgabe von der Lebensdauer einer einzelnen Modellsession entkoppelt.

### Beispiel: Verarbeitung eines großen Bestands

Ein Import soll 1000 unabhängige Dateien analysieren. Der Orchestrator erstellt pro Datei einen Task und speichert Quelle, Hash, Status, Ausgabe und Anzahl der Versuche. Ein Worker bearbeitet eine begrenzte Menge und schreibt Ergebnisse atomar. Beim Neustart werden abgeschlossene Tasks nicht erneut bearbeitet, sofern sich Quelle und Verarbeitungsversion nicht geändert haben. Vorübergehende Fehler erhalten begrenzte Retries; dauerhaft ungültige Dateien landen in einer Fehlerwarteschlange. Der Benutzer sieht, wie viele Dateien akzeptiert, offen oder fehlgeschlagen sind.

Eine Langzeitaufgabe braucht eine Gesamtgrenze für Zeit, Kosten und Aktionen. Wenn der Agent keine neuen Informationen oder Fortschritte mehr erzeugt, wird der Lauf gestoppt oder eskaliert. Der Fortschritt wird aus verifizierbaren Artefakten abgeleitet, nicht aus Modellmeldungen wie „fast fertig“. Zusammenfassungen enthalten Referenzen auf Belege und unveränderliche Anforderungen. Regelmäßige Qualitätsgates verhindern, dass sich Fehler durch Hunderte weitere Tasks fortsetzen.

**Test:** Unterbrich einen Lauf nach einer bekannten Anzahl erfolgreich gespeicherter Tasks. Starte den Prozess neu und kontrolliere, dass nur offene oder tatsächlich veränderte Einheiten bearbeitet werden. Simuliere außerdem einen Fehler unmittelbar nach einem Seiteneffekt, bevor der Abschluss gespeichert wurde.

## Technische Diagnose und Entscheidung

**Abnahmeprojekt: Ein wiederaufnehmbarer Batchlauf.** Erzeuge eine definierte Menge künstlicher Dateien und eine deterministische Verarbeitung, deren Ergebnis beispielsweise ein Dateihash und eine kurze Klassifikation ist. Unterbrich den Worker während des Batches und starte ihn neu. Bereits akzeptierte Artefakte sollen bei unverändertem Input erhalten bleiben. Ändere danach eine einzelne Quelldatei; nur die davon abhängigen Ergebnisse müssen neu berechnet werden. Simuliere sowohl einen vorübergehenden Fehler als auch eine dauerhaft ungültige Eingabe. Der Task-Store muss beide Fälle unterscheidbar erfassen. Prüfe zusätzlich, dass ein Gesamtkosten- oder Zeitbudget den Lauf kontrolliert stoppt. Eine spätere Wiederaufnahme kann mit neu genehmigtem Budget erfolgen. Dieses Verfahren demonstriert Langzeitfähigkeit ohne einen ständig wachsenden Dialog und ohne unkontrollierte Wiederholung abgeschlossener Arbeit.

## Verständnisfrage mit Musterlösung

Muss eine 48-Stunden-Aufgabe einen 48-Stunden-Chat besitzen? Lösung: nein, persistenter Zustand und neue begrenzte Kontextfenster genügen.

## Vertiefungsaufgabe

MVP: drei Tasks mit simuliertem Worker-Absturz. Abnahme: Wiederaufnahme ohne falschen Completed-Status.

[Kapitelübersicht und Quellen](README.md)
