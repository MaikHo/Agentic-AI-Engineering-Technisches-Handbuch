# 08 – Memory, RAG und Domain Knowledge

## Von Dokumenten zu überprüfbaren Antworten

Retrieval-Augmented Generation trennt gespeichertes Wissen von generativer Verarbeitung. Die Ingestion-Pipeline liest Dokumente, extrahiert Text und Struktur, erstellt Chunks und berechnet Embeddings. Beim Abruf wird die Frage in eine kompatible Repräsentation gebracht; der Index liefert Kandidaten, die nach Berechtigung, Relevanz und gegebenenfalls Reranking ausgewählt werden. Der Kontextbuilder fügt diese Kandidaten mit Herkunftsinformationen in die Modellanfrage ein.

Eine wichtige Fehleranalyse unterscheidet Retrieval- und Generierungsfehler. Wenn die richtige Belegstelle nicht im Kandidatenpool liegt, kann selbst ein perfektes Antwortmodell die Quelle nicht zitieren. Wenn sie enthalten ist, kann das Modell sie trotzdem falsch interpretieren. Evaluiere daher zuerst den Abruf anhand bekannter Belegstellen und anschließend die Antwort anhand fachlicher Kriterien. Ein einzelner Gesamtscore verschleiert, an welcher Pipeline-Stufe die Qualität verloren geht.

Für versionierte Inhalte reicht ein Dateiname als Identität nicht aus. Ein Chunk sollte Dokument-ID, Versionshash, Abschnitt, Quellposition und Berechtigungsinformationen tragen. Änderungen können so gezielt neu indexiert werden. Die Antwort muss zwischen belegtem Wissen und Schlussfolgerung unterscheiden. Bei fehlenden oder widersprüchlichen Informationen ist eine kenntlich gemachte Unsicherheit fachlich besser als eine überzeugend klingende Erfindung. Embeddings sind keine verschlüsselte Form des Dokuments; Zugriffsregeln und Löschprozesse bleiben erforderlich.

## Architekturübersicht

```mermaid
flowchart TD
    Dokument --> Chunking --> Embedding --> Index
    Frage --> Suche --> Index
    Index --> Reranking --> Kontext --> Modell
```

## Lernmodule

- [8.1 Gedächtnis](01_Gedächtnis.md)
- [8.2 Embeddings](02_Embeddings.md)
- [8.3 Chunking](03_Chunking.md)
- [8.4 Vektordatenbanken](04_Vektordatenbanken.md)
- [8.5 Hybrid Search und Reranking](05_Hybrid_Search_und_Reranking.md)
- [8.6 Agentic RAG](06_Agentic_RAG.md)

## Kapitelprojekt



Führe Beispiele/retrieval.py aus. Ergänze 20 Dokumente und miss Recall@3 anhand einer manuell erstellten Referenzliste.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://qdrant.tech/documentation/embeddings/ollama/

- https://arxiv.org/abs/2005.11401
