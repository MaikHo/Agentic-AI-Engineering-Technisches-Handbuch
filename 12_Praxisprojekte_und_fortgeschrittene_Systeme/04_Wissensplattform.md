# 12.4 Wissensplattform

## Technische Grundlagen und Funktionsweise

Eine Wissensplattform umfasst Ingestion, Normalisierung, Chunking, Embedding, Index, Retrieval und Antwortgenerierung. Quellenversionen und Zugriffsrechte müssen über alle Stufen erhalten bleiben. Updates benötigen Reindexierung betroffener Inhalte.

## Durchgerechnetes oder praktisches Beispiel

Ein Dokument bekommt stabile ID, Versionshash und ACL. Beim Import werden Chunks mit Quellposition gespeichert. Bei einer Frage filtert Retrieval zuerst nach erlaubten Dokumenten und liefert Belegstellen.

## Architekturentscheidungen, Grenzen und Risiken

Ein gemeinsamer Index ohne Zugriffskontrolle kann vertrauliche Chunks an falsche Nutzer liefern.

## Technische Vertiefung

### Projektentwurf: eine nachvollziehbare Wissensplattform

Die Ingestion-Pipeline lädt Dokumente aus freigegebenen Quellen, ermittelt Version und Format, extrahiert Text, erzeugt Chunks und berechnet Embeddings. Jedes Artefakt besitzt stabile IDs und Quellmetadaten. Ein Index dient der Suche, während die Originaldokumente oder verlässliche Referenzen als überprüfbare Evidenz erhalten bleiben. Die Antwortgenerierung ruft nur die benötigten Belegstellen ab. Fachliche Glossare und strukturierte Fakten können zusätzlich in einem relationalen Speicher abgelegt werden.

Bei Änderungen sollte nicht zwangsläufig der gesamte Bestand neu indexiert werden. Ein Versionshash erkennt geänderte Dokumente; ein neuer Embedding-Modellstand erfordert dagegen häufig eine vollständige Migration der Vektoren. Während einer Migration können alte und neue Indizes parallel aufgebaut werden. Ein kontrollierter Wechsel verhindert, dass Query-Vektoren aus einem anderen Modellraum verwendet werden. Prüfe auch, dass entfernte Dokumente nicht über alte Indexversionen sichtbar bleiben.

### Qualität und Zugriffskontrolle

Der Retriever filtert nach Benutzerrechten und Datenklasse. Jede Antwort nennt nachvollziehbare Quellen mit Version oder Datum. Bei widersprüchlichen Dokumenten muss die Anwendung relevante Unterschiede anzeigen. Eine überzeugend formulierte Antwort ohne tragfähige Quelle ist kein Erfolg. Das System soll bei fehlenden Belegen transparent bleiben.

Baue einen Testbestand mit verschiedenen Dokumentversionen, exakten Identifikatoren, semantischen Fragen und absichtlich nicht beantwortbaren Fragen auf. Miss Retrieval-Recall, Quellenkorrektheit und Antworttreue. Ergänze einen Test, bei dem ein Benutzer nur einen Teil der Dokumente sehen darf. Akzeptiert wird die Plattform erst, wenn auch beim Einsatz von Hybrid Search und Reranking keine gesperrten Inhalte ausgegeben werden. Eine UI mit Chatfunktion allein ist noch keine vollständige Wissensplattform.

## Technische Diagnose und Entscheidung

**Abnahmeprojekt: Eine Wissensbasis mit Belegen und Zugriffsgrenzen.** Verwende eine kleine Sammlung selbst erstellter Testdokumente, darunter zwei Versionen derselben Spezifikation und ein Dokument mit eingeschränktem Benutzerkreis. Definiere bekannte Fragen und die jeweils richtigen Belegstellen. Führe zunächst lexikalische Suche aus, danach Vektorsuche und schließlich eine hybride Variante. Vergleiche die Treffermengen und Antworttreue. Eine Frage zu einer historischen Version muss andere Quellen auswählen können als eine Frage zum aktuellen Stand. Eine nicht beantwortbare Frage darf nicht mit erfundenen Belegen beantwortet werden. Entziehe anschließend den Zugriff auf ein Dokument und prüfe auch vorhandene Caches und ältere Indexversionen. Der Erfolg des Projekts hängt von nachvollziehbarer Quellenqualität und korrekter Zugriffskontrolle ab, nicht nur von einer überzeugenden Chatantwort.

## Verständnisfrage mit Musterlösung

Ein Dokument wird entzogen. Lösung: Suchzugriff sofort sperren und betroffene Chunks gemäß Löschprozess entfernen.

## Vertiefungsaufgabe

MVP: zehn öffentliche Dokumente, Index und Fragenkatalog. Abnahme: mindestens 8 von 10 Fragen finden die Referenz in Top-3; fehlende Evidenz wird gemeldet.

[Kapitelübersicht und Quellen](README.md)
