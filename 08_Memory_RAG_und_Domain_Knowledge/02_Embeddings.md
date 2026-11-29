# 8.2 Embeddings

## Technische Grundlagen und Funktionsweise

Embeddings bilden Inhalte auf numerische Vektoren ab, die für eine gelernte Ähnlichkeitsaufgabe geeignet sind. Kosinusähnlichkeit ist das Skalarprodukt geteilt durch beide Normen. Bei normierten Vektoren entspricht sie dem Skalarprodukt.

## Durchgerechnetes oder praktisches Beispiel

Für a=(1,0) und b=(0.8,0.6) ist der Kosinus 0.8; für c=(0,1) ist er 0. Embedding-Koordinaten sind normalerweise nicht einzeln als Begriffe interpretierbar.

## Architekturentscheidungen, Grenzen und Risiken

Ähnlichkeit ist keine logische Wahrheit. Modelle für Query und Dokument müssen kompatibel sein; ein Modellwechsel kann Reindexierung verlangen.

## Technische Vertiefung

### Vektoren und Ähnlichkeitsräume

Ein Embedding-Modell bildet Text auf einen numerischen Vektor mit fester Dimension ab. Beim Training werden Repräsentationen so angepasst, dass für die vorgesehene Aufgabe verwandte Inhalte geeignete Ähnlichkeitswerte erhalten. Nicht jeder Embedding-Raum ist für semantische Suche geeignet; Modelle können auf unterschiedliche Sprachen, Domänen und Retrievalverfahren trainiert sein. Die Dimension allein ist kein Qualitätsmerkmal. Vektoren sind auch keine zuverlässig umkehrbare Kodierung des Ursprungstexts, können aber sensible Merkmale enthalten und müssen geschützt werden.

Die Kosinusähnlichkeit vergleicht die Richtung zweier Vektoren:

`cos(a,b) = (a · b) / (||a|| × ||b||)`

Für a=(1,2) und b=(2,4) beträgt sie 1, obwohl die Längen unterschiedlich sind. Bei normalisierten Vektoren entspricht das Skalarprodukt der Kosinusähnlichkeit. Euklidische Distanz misst dagegen den Abstand. Für Nullvektoren ist die Kosinusähnlichkeit nicht definiert. Das Modell beziehungsweise der Index gibt vor, welche Metrik zu verwenden ist. Eine beliebige Änderung der Distanzfunktion kann die Rankingqualität verschlechtern.

### Reindexierung und Kosten

Eine Million Vektoren mit jeweils 768 Float32-Werten benötigt bereits 3,072 GB dezimal allein für die Rohvektoren. Indexstrukturen, Payload, Replikate und temporäre Daten erhöhen den Bedarf. Ein Wechsel des Embedding-Modells ist typischerweise eine Datenmigration: Query- und Dokumentvektoren müssen aus demselben kompatiblen Raum stammen. Gleiche Dimension bedeutet nicht gleicher Raum. Speichere deshalb Modellkennung, Version und Normalisierungsstrategie mit dem Index. Ein Testset mit bekannten relevanten Dokumenten zeigt, ob die neue Version bessere Treffer erzielt. Prüfe besonders Fachbegriffe, mehrsprachige Anfragen und seltene exakte Bezeichner.

## Technische Diagnose und Entscheidung

**Diagnose: Ein Embedding-Modellwechsel verschlechtert die Suche massiv.** Kontrolliere, ob Query und Dokumente mit derselben Modellversion und dem vorgesehenen Eingabeformat erzeugt wurden. Einige Modelle unterscheiden Anfrage- und Dokumentpräfixe oder erwarten bestimmte Normalisierung. Ein alter Index kann trotz passender Vektordimension inkompatibel sein. Baue eine kleine neue Vergleichssammlung mit bekannten relevanten Dokumenten auf, bevor der gesamte Bestand migriert wird. Vergleiche Trefferqualität für Synonyme, exakte Bezeichner und domänenspezifische Begriffe. Wenn die Suchqualität hauptsächlich bei exakten Symbolnamen sinkt, kann eine lexikalische Zusatzsuche sinnvoll sein. Speichere die Modellkennung am Index und verhindere Queries mit inkompatiblen Profilen. Die Ähnlichkeitsmetrik und gegebenenfalls Normalisierung müssen ebenfalls zur vorgesehenen Modellverwendung passen.

## Verständnisfrage mit Musterlösung

Berechne die Ähnlichkeit von (2,0) und (1,0). Lösung: 1, obwohl die Vektorlängen unterschiedlich sind.

## Vertiefungsaufgabe

Berechne Vektoren für ähnliche und unähnliche Sätze; vergleiche Kosinusähnlichkeit und teste Fachbegriffe.

[Kapitelübersicht und Quellen](README.md)
