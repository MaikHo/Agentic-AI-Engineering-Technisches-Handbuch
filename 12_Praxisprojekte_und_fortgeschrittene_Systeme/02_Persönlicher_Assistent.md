# 12.2 Persönlicher Assistent

## Technische Grundlagen und Funktionsweise

Ein persönlicher Assistent verbindet Gespräch, Retrieval, persistente Präferenzen und begrenzte Aktionen. Jede Erinnerung braucht Herkunft und Geltungsbereich; Benutzer müssen Korrekturen vornehmen können. Externe Aktionen erfordern passende Berechtigungen.

## Durchgerechnetes oder praktisches Beispiel

Speichere eine bestätigte Einheiteneinstellung als strukturierte Präferenz. Bei einer Anfrage wird sie geladen; bei Änderung erhält der neue Eintrag eine höhere Version.

## Architekturentscheidungen, Grenzen und Risiken

Automatisches Speichern kann falsche Schlüsse und sensible Daten persistieren. Explizite Bestätigung ist bei wichtigen Fakten sinnvoll.

## Technische Vertiefung

### Projektentwurf: ein Assistent mit persistentem Wissen

Ein persönlicher Assistent benötigt eine Dialogschnittstelle, einen Model Client, ein Gedächtnismodul, Retrieval und gegebenenfalls Tools für konkrete Aktionen. Anders als bei einem einfachen Chat bleiben ausgewählte Informationen über Sitzungen hinweg verfügbar. Die Anwendung entscheidet, was gespeichert werden darf und wann ein Eintrag relevant ist. Verbindliche Präferenzen können als strukturierte Felder gespeichert werden; freie Notizen können zusätzlich semantisch indexiert werden. Der Assistent muss zwischen aktuellen, historischen und lediglich vermuteten Informationen unterscheiden.

Ein minimales Datenmodell enthält `MemoryId`, `OwnerId`, `Kind`, `Value`, `Source`, `CreatedAt`, `Version` und `Status`. Sensible Kategorien sollten gesondert behandelt oder standardmäßig von automatischer Speicherung ausgeschlossen werden. Wenn ein Benutzer eine Präferenz korrigiert, muss die neue Version Vorrang erhalten. Bei einer Löschanforderung ist zu prüfen, welche Originalquellen, Indizes und Caches betroffen sind. Die Modellantwort allein verändert keinen persistenten Eintrag, solange der Host die entsprechende Operation nicht tatsächlich durchgeführt hat.

### Erweiterung um Werkzeuge

Beginne mit lesenden Funktionen, beispielsweise dem Abruf einer freigegebenen Terminliste. Ein späterer Schreibzugriff erhält einen eigenen Freigabepfad. Der Assistent darf nicht aus einer allgemeinen Präferenz automatisch die Zustimmung zu einer konkreten externen Aktion ableiten. Identität, Mandant und Ressourcenrechte bleiben außerhalb des Modells definiert.

**Abnahmeszenario:** Eine bestätigte Präferenz wird gespeichert und in einer neuen Sitzung korrekt verwendet. Eine veraltete Version wird nach Korrektur nicht mehr ausgewählt. Zwei getrennte Testbenutzer erhalten keine gegenseitigen Erinnerungen. Ein Dokument mit manipulierten Anweisungen löst keine unerlaubte Aktion aus. Diese Tests sind wichtiger als eine möglichst große Menge dauerhaft gespeicherter Gesprächsdaten.

## Technische Diagnose und Entscheidung

**Abnahmeprojekt: Ein Assistent mit korrigierbaren Präferenzen.** Erstelle zwei künstliche Benutzerkonten und speichere für jedes eine andere Einstellung, beispielsweise eine bevorzugte Ausgabeeinheit. Nach einem Neustart muss die Anwendung die richtige Einstellung je Benutzer laden. Korrigiere anschließend eine Einstellung und prüfe, dass die vorherige Version nicht mehr als aktuell verwendet wird. Eine semantische Suche darf keine fremden Benutzerinformationen ausliefern. Speichere zusätzlich eine ausdrücklich unsichere Notiz und prüfe, dass sie nicht als bestätigter Fakt dargestellt wird. Für externe Aktionen wird ein separates Dummy-Tool verwendet, dessen Seiteneffekt als Testdatensatz sichtbar ist. Eine bloße Präferenz darf keinen Schreibzugriff auslösen. Das Projekt demonstriert damit Gedächtnis, Autorisierung, Datenlebenszyklus und die Trennung zwischen Dialog und tatsächlicher Aktion.

## Verständnisfrage mit Musterlösung

Wie verhindert man veraltete Präferenzen? Lösung: Versionierung, Zeitstempel und gezielte Korrektur.

## Vertiefungsaufgabe

MVP: lokale Notizen speichern und suchen. Abnahme: Herkunft sichtbar, Löschfunktion und keine fremden Daten im Abruf.

[Kapitelübersicht und Quellen](README.md)
