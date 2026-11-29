# 8.5 Hybrid Search und Reranking

## Technische Grundlagen und Funktionsweise

Hybrid Search kombiniert lexikalische und semantische Suche. BM25 bevorzugt relevante Termübereinstimmungen, Embeddings ähnliche Bedeutung. Reciprocal Rank Fusion kombiniert Ranglisten durch Summieren von 1/(k+rank), ohne Score-Skalen angleichen zu müssen. Ein Reranker bewertet anschließend Query-Dokument-Paare genauer.

## Durchgerechnetes oder praktisches Beispiel

Bei k=60 und Dokument A auf Rang 1 und 3 beträgt der RRF-Score 1/61+1/63≈0.03227. Ein nur einmal gefundenes Dokument auf Rang 1 erhält 0.01639.

## Architekturentscheidungen, Grenzen und Risiken

Reranking verbessert oft Präzision, kostet aber Rechenzeit und kann nur vorhandene Kandidaten bewerten.

## Technische Vertiefung

### Lexikalische und semantische Signale kombinieren

Vektorsuche kann sprachlich ähnliche Inhalte finden, auch wenn die Wortwahl abweicht. Lexikalische Suche, beispielsweise BM25, berücksichtigt konkrete Begriffe und ihre Häufigkeit und ist daher besonders bei Produktcodes, Fehlermeldungen und Symbolnamen nützlich. Beide Verfahren haben unterschiedliche Fehlerprofile. Ein hybrides Retrieval nutzt beide Kandidatenlisten. Rohscores unterschiedlicher Suchverfahren sind meist nicht unmittelbar vergleichbar, weil sie verschiedene Skalen besitzen.

Reciprocal Rank Fusion (RRF) kombiniert Rangpositionen statt Rohscores: Für ein Dokument wird über die Listen `1/(k + Rang)` summiert. Bei k=60 erhält ein Dokument auf Rang 1 der ersten und Rang 3 der zweiten Liste ungefähr 0,0323. Ein nur auf Rang 1 der zweiten Liste vorkommendes Dokument erhält ungefähr 0,0164. Der Wert k ist ein einstellbarer Fusionsparameter, kein universeller Qualitätswert. RRF belohnt Dokumente, die von mehreren Verfahren weit oben eingeordnet werden.

### Reranking als zweite Stufe

Ein Cross-Encoder bewertet typischerweise Query und Kandidat gemeinsam und kann dadurch feinere Beziehungen erfassen als unabhängig berechnete Embeddings. Weil für jedes Paar eine zusätzliche Inferenz nötig ist, wird er häufig nur auf eine begrenzte Kandidatenmenge angewandt. Retrieval wählt beispielsweise 50 Kandidaten aus, der Reranker ordnet sie neu, die besten 5 gelangen in den Kontext. Falls ein relevantes Dokument nie in der Kandidatenmenge enthalten ist, kann der Reranker es nicht zurückholen.

Evaluiere Kandidatengenerierung und endgültiges Ranking getrennt. Nutze Recall@50, MRR oder nDCG für Rangqualität und prüfe zusätzlich Antworttreue. Quellen: [BM25 and Beyond](https://doi.org/10.1561/1500000019), [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114).

## Technische Diagnose und Entscheidung

**Diagnose: Ein Reranker bevorzugt sprachlich überzeugende, aber veraltete Dokumente.** Aktualität und Autorität sind nicht automatisch im semantischen Ranking enthalten. Ergänze Metadatenfilter oder eine fachliche Priorisierung, wenn nur gültige Spezifikationen verwendet werden dürfen. Alte Versionen können weiterhin relevant sein, wenn ausdrücklich nach historischen Änderungen gefragt wird. In diesem Fall muss die Anfrage den zeitlichen Geltungsbereich bestimmen. Ein Reranker bewertet typischerweise Relevanz zur Frage, nicht zwingend die rechtliche oder organisatorische Gültigkeit eines Dokuments. Kontrolliere deshalb die Kandidatenmenge und die ausgewählten Belege getrennt. Für häufige exakte Bezeichner kann BM25 ein wichtiger Baseline-Kandidat bleiben. Vergleiche Fusion und Reranking auf denselben Fragen und überprüfe die resultierenden Quellen, statt nur die durchschnittliche Ähnlichkeit zu betrachten.

## Verständnisfrage mit Musterlösung

Was passiert, wenn der richtige Treffer nicht im Kandidatenpool liegt? Lösung: der Reranker kann ihn nicht zurückholen.

## Vertiefungsaufgabe

Vergleiche BM25, Dense Retrieval und Reciprocal Rank Fusion anhand Recall@5; teste anschließend einen Reranker.

[Kapitelübersicht und Quellen](README.md)
