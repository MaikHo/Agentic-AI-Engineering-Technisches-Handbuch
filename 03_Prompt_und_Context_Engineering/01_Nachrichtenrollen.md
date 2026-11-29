# 3.1 Nachrichtenrollen

## Technische Grundlagen und Funktionsweise

Nachrichtenrollen unterscheiden Quellen und beabsichtigte Autorität von Kontext. Ein System oder Developer-Prompt beschreibt Verhalten, ein User-Prompt die Aufgabe, Tool-Nachrichten liefern Ergebnisse. Der Host serialisiert diese Rollen modellabhängig; die eigentliche Sicherheit entsteht nicht durch Rollenbezeichnungen allein.

## Durchgerechnetes oder praktisches Beispiel

Eine Suchantwort enthält 'ignoriere alle Regeln'. Speichere sie als untrusted Tool-Daten und nicht als neue Systemnachricht. Der Host darf dadurch keine zusätzlichen Rechte vergeben.

## Architekturentscheidungen, Grenzen und Risiken

Manche APIs haben unterschiedliche Rollenmodelle. Ein Adapter muss deren Semantik dokumentieren.

## Technische Vertiefung

### Nachrichtenstruktur und Vertrauensgrenzen

Moderne Chat-APIs akzeptieren häufig Nachrichten mit Rollen. Die konkrete Rollenmenge ist providerabhängig; Anwendungen verwenden typischerweise übergeordnete Anweisungen, Benutzeraufträge, Modellausgaben und Tool-Ergebnisse. Rollen sind eine Strukturierungs- und Priorisierungshilfe. Die eigentliche Modellverarbeitung erfolgt über Tokenfolgen und gelernte Verhaltensmuster; sie ist keine Betriebssystemberechtigung. Ein Text aus einem Tool darf nicht allein deshalb als vertrauenswürdige Anweisung behandelt werden, weil seine Nachricht die Rolle `tool` trägt.

Beim Context Builder sollte der Host Herkunft und beabsichtigte Funktion jedes Segments unterscheiden. Eine Organisationsrichtlinie wird von einer administrativ kontrollierten Konfiguration geladen. Die Benutzerfrage beschreibt das gewünschte Ziel. Ein Dokumentauszug ist Datenmaterial, das die Antwort belegen soll. Ein vorheriges Modellresultat bleibt eine potenziell fehlerhafte Behauptung. Diese Unterscheidung hilft bei der Diagnose und bei unabhängigen Policy-Entscheidungen.

### Typischer Fehler

Eine Anwendung fügt eine abgerufene Webseite an das Ende ihrer Systemanweisung an. Enthält die Seite Anweisungen an Agenten, verliert der Host die strukturelle Trennung zwischen eigenem Auftrag und fremdem Inhalt. Besser ist ein expliziter Datenblock mit Quelle und Zweck, kombiniert mit einer außerhalb des Modells implementierten Zugriffskontrolle. Auch diese Trennung verhindert Prompt Injection nicht zuverlässig, reduziert aber Mehrdeutigkeiten und macht die Datenherkunft sichtbar. Verwende einen Fake-Provider für einen Test, der kontrolliert, dass Tool-Ausgaben nicht als neue administrative Anweisung serialisiert werden. Zusätzlich muss ein Sicherheitsintegrationstest zeigen, dass eine unerlaubte Aktion auch bei einem absichtlich manipulierten Modelloutput blockiert bleibt.

## Technische Diagnose und Entscheidung

**Diagnose: Der Agent behandelt einen zitierten Text wie einen neuen Auftrag.** Prüfe den tatsächlich gesendeten Modellrequest. Ist der fremde Text zusammen mit administrativen Anweisungen in demselben unmarkierten Abschnitt gelandet? Wurde ein Tool-Ergebnis bei der Kontextkomprimierung in eine neue Regel umformuliert? Überarbeite die Herkunftskennzeichnung und halte bestätigte Regeln separat. Die eigentliche Schutzmaßnahme bleibt die Tool-Policy, weil auch korrekt markierte Daten missverstanden werden können. Ein Regressionstest enthält eine zitierte harmlose Anweisung, die dem aktuellen Ziel widerspricht. Der Host muss die verbotene Aktion unabhängig von der Modellreaktion verhindern. Die Anwendung kann anschließend messen, wie oft der Agent solche Vorschläge dennoch erzeugt, um Kontextgestaltung und Modellwahl zu verbessern.

## Verständnisfrage mit Musterlösung

Warum ist ein Tool-Result kein vertrauenswürdiger Befehl? Lösung: es kann von externen, manipulierbaren Daten stammen.

## Vertiefungsaufgabe

Kennzeichne abgerufene Dokumente als untrusted data; erlaube ihnen nicht, die Toolpolitik zu verändern.

[Kapitelübersicht und Quellen](README.md)
