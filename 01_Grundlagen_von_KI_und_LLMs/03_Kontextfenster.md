# 1.3 Kontextfenster

## Technische Grundlagen und Funktionsweise

Das Kontextfenster begrenzt die gleichzeitig verarbeitbare Sequenz. Prefill berechnet die Repräsentationen des Eingabeprefixes; beim autoregressiven Decode werden neue Tokens einzeln ergänzt. KV-Caches speichern Schlüssel und Werte früherer Positionen je Schicht, nicht deren vollständige Bedeutung. Bei voller Attention wächst der Cache linear mit der Sequenzlänge; Prefill-Attention hat quadratische Rechenkomplexität in der Länge.

## Durchgerechnetes oder praktisches Beispiel

Für 32 Schichten, 8 KV-Heads, Head-Dimension 128, BF16 und 32768 Tokens ergibt 2×32×8×128×2×32768 = 4 GiB KV-Speicher pro Sequenz. Sliding Window, quantisierte Caches und andere Architekturen ändern diese Rechnung.

## Architekturentscheidungen, Grenzen und Risiken

Langer Kontext ersetzt keine gezielte Informationsauswahl. Reserviere Platz für Ausgaben, Tool-Schemata und unerwartete Ergebnisse; prüfe effektive statt beworbene Kontextgröße.

## Technische Vertiefung

### Prefill, Decode und Cache

Ohne Cache müsste bei jeder Generierung die komplette bisherige Sequenz erneut durch alle Schichten verarbeitet werden. Der KV-Cache speichert für jede frühere Position die Key- und Value-Projektionen. Beim nächsten Schritt wird nur die neue Position durch die Schichten verarbeitet; ihre Query kann die gespeicherten Keys und Values nutzen. Dieser Cache ist flüchtiger Inferenzzustand, kein langfristiges Gedächtnis und keine Komprimierung der semantischen Inhalte. Er ist nur für das passende Modell und den exakten Prefix wiederverwendbar. Werden Systemanweisungen oder frühere Nachrichten geändert, kann ein zuvor berechneter Prefix ungültig werden.

```mermaid
sequenceDiagram
 participant H as Host
 participant M as Modellserver
 participant K as KV-Cache
 H->>M: Eingabesequenz (Prefill)
 M->>K: Keys und Values aller Eingabepositionen
 loop Autoregressives Decode
 M->>K: Cache lesen und neue Position ergänzen
 M-->>H: Tokenfragment
 end
```

Die theoretische Kontextgrenze unterscheidet sich von der tatsächlich sinnvoll nutzbaren Länge. Positionsembeddings, Trainingsverteilung, Serverkonfiguration und GPU-Speicher beeinflussen das Verhalten. Sliding-Window-Attention beschränkt die direkt berücksichtigten früheren Positionen; Grouped-Query Attention reduziert die Anzahl der KV-Heads gegenüber Query-Heads. Die im Grundlagenteil angegebene Speicherformel setzt volle Attention und gleichförmige Schichten voraus und erfasst nicht temporäre Tensoren, Allocator-Overhead oder Modelle mit hybriden Architekturen.

### Budgetplanung

Bei einem gemeinsamen Limit von 32768 Tokens könnte ein Host 4096 für die Antwort, 2500 für Systemregeln und Tools, 6000 für Gesprächshistorie und 2000 für Reserve einplanen. Damit bleiben 18172 Tokens für die eigentliche Aufgabe und Retrieval. Ist der Prompt zu groß, muss die Auswahl vor dem Modellaufruf erfolgen; einfaches Abschneiden am Ende kann genau die aktuelle Frage entfernen. Ein Modellserver kann abweichende Eingabe- und Ausgabelimits besitzen. Messe Time to First Token separat von der Generierungsgeschwindigkeit. Referenz: [KV-Cache-Erklärung](https://huggingface.co/docs/transformers/main/cache_explanation).

## Technische Diagnose und Entscheidung

**Diagnose: Ein Modell passt in den GPU-Speicher, bricht aber bei längeren Eingaben ab.** Die Gewichtsgröße allein reicht nicht zur Dimensionierung. Miss Speicher im unbelasteten Zustand, nach Modellladevorgang und bei verschiedenen Kontextlängen. Wenn der Speicherbedarf proportional zur Anzahl aktiver Tokens steigt, spricht das für einen Cache-Effekt; ein großer einmaliger Peak beim Prefill kann dagegen durch temporäre Tensoren verursacht werden. Reduziere zunächst Kontextlänge und Parallelität, statt sofort ein anderes Modell einzusetzen. Ein Cache mit geringerer Präzision kann Speicher sparen, benötigt jedoch geeignete Runtime-Unterstützung und Qualitätsmessung. Prefix-Caching kann wiederholte Berechnung reduzieren, hält aber ebenfalls Speicher belegt. Dokumentiere deshalb nicht nur eine maximal mögliche Sequenz, sondern eine stabile Kapazität für den gewünschten Betrieb.

## Verständnisfrage mit Musterlösung

Verdopple die Sequenzlänge im Beispiel. Lösung: 8 GiB Cache unter denselben Annahmen.

## Vertiefungsaufgabe

Plane 32 768 Tokens: reserviere 4096 für Ausgabe, 4096 für Tools und 2048 für Systemregeln; begrenze den restlichen Input auf 22 528.

[Kapitelübersicht und Quellen](README.md)
