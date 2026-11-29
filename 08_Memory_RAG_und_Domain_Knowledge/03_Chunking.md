# 8.3 Chunking

## Technische Grundlagen und Funktionsweise

Chunking zerlegt Dokumente in abrufbare Einheiten. Feste Tokenfenster sind einfach, strukturbezogene Abschnitte erhalten Überschriften und semantische Grenzen. Overlap vermindert Grenzverluste, erzeugt aber Redundanz. Metadaten erhalten den Weg zur Originalquelle.

## Durchgerechnetes oder praktisches Beispiel

Ein 1000-Token-Text mit Fenstern von 300 und Overlap 50 verwendet Schrittweite 250; Startpositionen 0,250,500,750 ergeben vier Chunks.

## Architekturentscheidungen, Grenzen und Risiken

Zu kleine Chunks verlieren Zusammenhänge, zu große verschlechtern präzises Retrieval und erhöhen Kontextkosten.

## Technische Vertiefung

### Dokumentgrenzen und semantische Kohärenz

Chunking zerlegt große Dokumente in Einheiten, die ein Retrievalsystem einzeln indexieren und später in den Modellkontext aufnehmen kann. Feste Fenster sind einfach zu implementieren und berechenbar. Sie können jedoch Sätze, Tabellen, Funktionsdefinitionen oder Überschriften von ihrem Kontext trennen. Strukturorientierte Verfahren berücksichtigen Absätze, Kapitel, Markdown-Überschriften oder Syntaxbäume. Für Quellcode kann eine Funktion oder Klasse eine geeignete Einheit sein; für technische Spezifikationen eher ein fachlicher Abschnitt.

```mermaid
flowchart TD
 D[Dokument mit Struktur] --> P[Parser und Normalisierung]
 P --> S[Semantische Abschnitte]
 S --> C[Begrenzte Chunks mit Metadaten]
 C --> E[Embeddings]
 C --> M[Quellpfad, Version und Position]
 E --> I[Index]
 M --> I
```

Überlappung kann Informationen an Grenzen erhalten, erhöht aber Anzahl ähnlicher Treffer und Speicherbedarf. Bei 10000 Tokens, Fenstergröße 500 und Overlap 100 beträgt der Schritt 400 Tokens. Die Zahl der Fenster beträgt näherungsweise 25, wenn am Ende auch ein verkürztes Fenster aufgenommen wird. Ohne Overlap sind es 20. Die genaue Zahl hängt von der Implementierung ab. Größere Chunks erhalten mehr Kontext, erschweren aber gezielte Treffer; kleinere Chunks sind präziser, können relevante Erklärungen fragmentieren.

### Messung statt fester Universalwerte

Erstelle eine Menge von Fragen mit bekannten Belegabschnitten. Vergleiche mehrere Chunkgrößen und strukturorientierte Verfahren bei identischem Embedding-Modell. Miss Recall@k, Anzahl redundanter Treffer und Gesamttokens der abgerufenen Belege. Bewahre Dokument-ID, Überschrift, Zeichen- oder Zeilenbereich und Versionshash auf. Ein Retrievalsystem ohne Quellposition kann zwar ähnliche Texte finden, erschwert aber die Überprüfung der Antwort und gezielte Aktualisierungen.

## Technische Diagnose und Entscheidung

**Diagnose: Retrieval findet eine Definition, aber nicht die zugehörige Ausnahme.** Prüfe die Chunkgrenzen im Originaldokument. Eine Überschrift kann einem anderen Chunk zugeordnet sein, oder die Ausnahme steht direkt hinter einem festen Tokenfenster. Strukturorientierte Abschnitte oder ein gezielter Abruf benachbarter Chunks können dieses Problem lösen. Eine pauschale Verdopplung der Chunkgröße erhöht dagegen möglicherweise irrelevanten Kontext. Bewahre Beziehungen wie `parent_section`, `previous_chunk` und `next_chunk` auf. Wenn ein kleiner Treffer eine umfangreichere Erläuterung benötigt, kann der Host gezielt den Elternabschnitt laden. Evaluiere, wie oft solche Nachladungen nötig sind und ob sie die Antworttreue verbessern. Besonders Tabellen sollten zusammen mit Spaltenüberschriften und Einheiten verarbeitet werden, weil einzelne isolierte Zellen ohne Kontext missverständlich sind.

## Verständnisfrage mit Musterlösung

Wie testest du die Chunk-Größe? Lösung: feste Fragen mit bekannten Belegstellen, Recall@k und Antwortqualität messen.

## Vertiefungsaufgabe

Vergleiche feste 300-Token-Chunks mit abschnittsbasiertem Chunking an zehn Fragen mit bekannten Fundstellen.

[Kapitelübersicht und Quellen](README.md)
