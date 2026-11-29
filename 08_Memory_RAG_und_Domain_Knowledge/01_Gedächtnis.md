# 8.1 Gedächtnis

## Technische Grundlagen und Funktionsweise

Agentengedächtnis ist extern gespeicherte Information, nicht notwendigerweise eine Änderung von Modellgewichten. Episodisch umfasst Ereignisse, semantisch Fakten, prozedural wiederverwendbare Abläufe. Arbeitsgedächtnis ist der aktuell zusammengestellte Kontext.

## Durchgerechnetes oder praktisches Beispiel

Ein Assistent speichert eine bestätigte Präferenz mit Quelle, Zeitstempel und Geltungsbereich. Bei späterer Anfrage lädt er nur relevante Einträge und kennzeichnet veraltete Daten.

## Architekturentscheidungen, Grenzen und Risiken

Persistenz kann falsche oder sensible Fakten konservieren. Korrektur, Löschung, Zugriffskontrolle und Ablaufzeiten sind Teil des Designs.

## Technische Vertiefung

### Gedächtnisarten und Speicherverträge

Gedächtnis in einem Agentensystem ist keine automatische Eigenschaft des LLM. Bei unveränderten Modellgewichten entstehen neue Erinnerungen durch externe Speicherung und späteres Laden in den Kontext. Kurzfristiger Arbeitszustand enthält die aktuell benötigten Fakten und Artefakte. Episodisches Gedächtnis beschreibt vergangene Ereignisse, semantisches Gedächtnis allgemeine Fakten und prozedurales Gedächtnis wiederverwendbare Abläufe. Diese Begriffe sind nützliche Architekturmetaphern, keine Garantie für menschliche Gedächtnisfunktionen.

```mermaid
flowchart LR
 E[Ereignis oder bestätigte Information] --> V[Validierung und Klassifikation]
 V --> S[Persistenter Speicher]
 Q[Aktuelle Aufgabe] --> R[Relevante Einträge abrufen]
 S --> R --> C[Kontext mit Herkunft]
```

Ein persistenter Eintrag sollte Herkunft, Zeitpunkt, Geltungsbereich, Version und gegebenenfalls Ablaufdatum besitzen. Eine Annahme darf nicht dieselbe Verbindlichkeit wie eine bestätigte Information erhalten. Widersprüchliche Erinnerungen müssen anhand von Aktualität und Autorität behandelt werden, statt zufällig einen ähnlichen Text auszuwählen. Sensible Informationen sollten nicht automatisch dauerhaft gespeichert werden. Benutzer benötigen eine Möglichkeit, falsche Einträge zu korrigieren und Aufbewahrungsregeln anzuwenden.

### Speicherwahl

Für verbindliche Präferenzen oder Task-Status ist eine relationale Datenbank oft besser geeignet als ein Vektorindex. Semantische Suche eignet sich für unstrukturierte Gesprächsnotizen oder Dokumente. Ein hybrider Speicher kann beide verbinden. Bei einer Korrektur wird der alte Eintrag deaktiviert oder gemäß Löschregeln entfernt; ein neuer Eintrag erhält einen klaren Geltungsbeginn. Prüfe insbesondere, ob Caches, Suchindizes und Backups veraltete oder gelöschte Informationen weiterhin ausliefern. Gedächtnisverwaltung benötigt damit sowohl Datenmodellierung als auch Retrieval und Datenschutz.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Soll ein neuer Sachverhalt dauerhaft gespeichert werden?** Unterscheide die aktuelle Arbeitsinformation von einer langfristig nützlichen, bestätigten Aussage. Ein einmaliger Fehlerzustand kann für den aktuellen Task relevant sein, aber später veraltet sein. Eine bestätigte Einstellung besitzt einen klaren Geltungsbereich und kann strukturiert gespeichert werden. Unsichere Modellinterpretationen sollten nicht als verbindliche Fakten persistiert werden. Verwende für wichtige Einträge explizite Herkunft und Versionsdaten. Wenn ein späterer Abruf widersprüchliche Einträge findet, muss die Anwendung den Konflikt anhand ihrer Regeln behandeln oder anzeigen. Teste die Korrektur einer Information über mehrere Sitzungen hinweg. Ein Vektorindex kann ähnliche Texte wiederfinden, entscheidet jedoch nicht zuverlässig, welche Aussage aktuell gültig oder autorisiert ist.

## Verständnisfrage mit Musterlösung

Warum ist ein Chat-Log kein ausreichendes semantisches Gedächtnis? Lösung: Fakten sind nicht aufgelöst, aktuell oder gezielt abrufbar.

## Vertiefungsaufgabe

Speichere Fakten mit Quelle, Zeitstempel und Mandant; lösche oder korrigiere veraltete Aussagen nachvollziehbar.

[Kapitelübersicht und Quellen](README.md)
