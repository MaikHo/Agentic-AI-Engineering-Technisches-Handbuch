# 8.4 Vektordatenbanken

## Technische Grundlagen und Funktionsweise

Vektordatenbanken speichern Vektoren samt Metadaten und unterstützen Ähnlichkeitssuche. Exact Search berechnet alle Distanzen; ANN-Indizes wie HNSW navigieren einen Graphen für schnellere approximative Suche. Parameter verändern Recall, RAM und Latenz.

## Durchgerechnetes oder praktisches Beispiel

Für eine Million Vektoren mit 768 Float32-Dimensionen benötigen allein die Rohvektoren rund 3.072 GB dezimal. Graph, Payload, Replikation und Speicherverwaltung kommen hinzu.

## Architekturentscheidungen, Grenzen und Risiken

ANN kann relevante Nachbarn übersehen. Metadatenfilter und Mandantengrenzen müssen bereits bei Retrieval berücksichtigt werden.

## Technische Vertiefung

### Exakte und approximative Vektorsuche

Bei einer exakten Suche wird die Distanz des Query-Vektors zu allen zulässigen Dokumentvektoren berechnet. Für kleine Datenbestände ist das oft ausreichend und liefert eine geeignete Referenz für Qualitätsmessungen. Bei großen Beständen werden Approximate-Nearest-Neighbor-Verfahren eingesetzt. HNSW verwendet eine mehrstufige Graphstruktur, über die geeignete Nachbarn gefunden werden, ohne alle Vektoren zu vergleichen. Die Suche ist dadurch typischerweise schneller, kann aber relevante Nachbarn übersehen.

Parameter beeinflussen Speicherverbrauch, Indexaufbau und Suchqualität. Eine höhere Graphkonnektivität kann den Speicherbedarf und die Aufbauzeit erhöhen. Ein größerer Suchaufwand zur Anfragezeit kann Recall verbessern, erhöht aber die Latenz. Die genaue Semantik und Bezeichnung dieser Parameter hängt von der Datenbankimplementierung ab. Produktive Systeme müssen außerdem Metadatenfilter, Updates, Replikation und Backups berücksichtigen.

### Datenbank als mehr als Vektorliste

Ein Eintrag benötigt neben seinem Vektor häufig Dokument-ID, Mandant, ACL, Inhalt oder Artefaktreferenz und Versionsmetadaten. Die Zugriffsfilterung muss so in die Suche integriert werden, dass keine fremden Ergebnisse an den Benutzer oder das Modell gelangen. Einfaches Herausfiltern nach einer globalen Top-k-Suche kann zudem dazu führen, dass kaum erlaubte relevante Treffer übrig bleiben. Verwende die vom Index unterstützte Filterstrategie und evaluiere sie unter realistischen Datenverteilungen.

Vergleiche zunächst exakte Suche und HNSW auf einem repräsentativen Teilbestand. Erfasse Recall@10 relativ zur exakten Suche, p95-Latenz, Speicherbedarf und Indexaufbauzeit. Eine zusätzliche Datenbank ist nur gerechtfertigt, wenn sie benötigte Funktionen oder Skalierung bietet. Primärquelle: [Efficient and robust approximate nearest neighbor search using HNSW](https://arxiv.org/abs/1603.09320).

## Technische Diagnose und Entscheidung

**Diagnose: Eine Vektorsuche liefert bei restriktiven Filtern zu wenige Treffer.** Prüfe, ob der Index die Filter vor, während oder nach der Kandidatensuche berücksichtigt. Wenn zunächst zehn globale Treffer ermittelt und anschließend neun nicht erlaubte Dokumente entfernt werden, bleibt nur ein Ergebnis, obwohl viele passende erlaubte Dokumente existieren könnten. Verwende eine geeignete gefilterte Suchstrategie und erhöhe gegebenenfalls den Suchaufwand. Sicherheitsanforderungen haben Vorrang vor Recall. Teste mit einem repräsentativen Bestand, in dem relevante Dokumente verschiedener Mandanten absichtlich nahe beieinanderliegen. Miss Trefferqualität innerhalb des zulässigen Datenbestands. Wenn die Datenmenge klein ist, kann eine exakte gefilterte Suche einfacher und zuverlässiger sein. Ein zusätzlicher ANN-Index ist erst sinnvoll, wenn die Messwerte einen tatsächlichen Skalierungsvorteil zeigen.

## Verständnisfrage mit Musterlösung

Warum ist die Rohgröße nicht die Server-RAM-Anforderung? Lösung: Index, Cache, Replikation und Disk-Strategien beeinflussen Bedarf.

## Vertiefungsaufgabe

Speichere doc_id, Abschnitt, Revision und Zugriffsklasse. Filtere nach erlaubten Dokumenten vor der Ausgabe.

[Kapitelübersicht und Quellen](README.md)
