# 1.1 Sprachmodelle

## Technische Grundlagen und Funktionsweise

Ein Sprachmodell ist eine parametrisierte Funktion, die aus einer Tokenfolge eine Verteilung über mögliche nächste Tokens berechnet. Beim Training wird häufig die negative Log-Likelihood des richtigen Folgetokens minimiert. Ein Decoder-Transformer verarbeitet Token-Embeddings, Positionsinformation, maskierte Selbstaufmerksamkeit und Feedforward-Blöcke; Residualverbindungen erhalten den Informationsfluss. Attention berechnet softmax(QKᵀ/√d) V. Die kausale Maske verhindert Zugriff auf zukünftige Positionen. Die Gewichte ändern sich bei normaler Inferenz nicht.

## Durchgerechnetes oder praktisches Beispiel

Bei drei möglichen Folgetokens mit Logits 2, 1 und 0 liefert Softmax ungefähr 0,665, 0,245 und 0,090. Greedy Decoding wählt das erste Token; Sampling zieht aus der Verteilung. Temperatur T skaliert die Logits vor Softmax.

## Architekturentscheidungen, Grenzen und Risiken

Eine hohe Wahrscheinlichkeit ist kein Wahrheitsbeweis. Trainingsdaten, Nachtraining und Prompt beeinflussen die Ausgabe; externe Fakten müssen separat überprüft werden.

## Technische Vertiefung

### Vom Training zur Ausgabe

Ein Modell besitzt mehrere Arten von Parametern: die Einbettungsmatrix, Projektionen für Attention, Matrizen für die Feedforward-Netze und die Ausgabeprojektion. Für ein Token mit ID i wird zunächst ein Vektor aus der Einbettungsmatrix ausgewählt. Ein Transformerblock transformiert diesen Vektor unter Berücksichtigung anderer Positionen der Sequenz. Die Ergebnisvektoren sind keine direkt lesbaren Datenbankeinträge, sondern verteilte Repräsentationen. Bei einem klassischen Decoder wird am Ende der Vektor der letzten Position durch die Ausgabeprojektion in einen Logit pro Vokabulareintrag übersetzt. Softmax normalisiert diese Werte zu Wahrscheinlichkeiten. Training berechnet aus dem Fehler zwischen Verteilung und Zieltoken Gradienten und verändert die Parameter; die Inferenz verwendet die fertig trainierten Parameter.

Query, Key und Value haben unterschiedliche Rollen: Eine Query beschreibt, welche Information eine Position abfragt; Keys liefern Merkmale, anhand derer andere Positionen bewertet werden; Values liefern den gewichteten Informationsbeitrag. Alle drei werden aus den internen Repräsentationen über gelernte Projektionen erzeugt. Die Division durch die Quadratwurzel der Head-Dimension verhindert, dass große Skalarprodukte Softmax unnötig stark sättigen. Mehrere Attention-Heads können verschiedene Beziehungen modellieren. Attention-Gewichte sind trotzdem keine vollständige kausale Erklärung einer Antwort, denn auch Feedforward-Blöcke und Residualpfade tragen zum Ergebnis bei.

```mermaid
flowchart LR
 A[Text] --> B[Tokenizer] --> C[Embedding und Position] --> D[Transformerblöcke] --> E[Logits] --> F[Sampling] --> G[Neues Token]
 G --> D
```

### Training, Anpassung und Schlussfolgerung unterscheiden

Pretraining lernt statistische Zusammenhänge aus großen Datenmengen. Instruction Tuning und Präferenztraining verändern anschließend die Wahrscheinlichkeit hilfreicher Antworten. Fine-Tuning eignet sich insbesondere für wiederkehrende Ausgabeformate oder Aufgabenverhalten; ein Suchindex ist dagegen die bessere Wahl, wenn sich einzelne Dokumente häufig ändern oder ihre Herkunft nachweisbar bleiben muss. Beide Techniken können kombiniert werden. Weder eine höhere Parameterzahl noch ein niedriger Trainingsverlust garantiert aktuelle Fakten oder korrekte Berechnungen. Ein sinnvolles Experiment vergleicht deshalb Faktenfragen mit einem unabhängigen Sollwert, nicht mit der Selbstbewertung des Modells. Primärquelle: [Attention Is All You Need](https://arxiv.org/abs/1706.03762).

## Technische Diagnose und Entscheidung

**Diagnose: Das Modell gibt eine plausibel klingende, aber falsche Zahl aus.** Untersuche zuerst, ob die Aufgabe Wissen, exakte Berechnung oder Interpretation erfordert. Eine arithmetische Berechnung sollte an einen Rechner delegiert werden, anstatt die Modellparameter als Taschenrechner zu behandeln. Eine aktuelle Tatsache benötigt eine überprüfbare Quelle. Bei einer Stilaufgabe hingegen ist die sprachliche Plausibilität selbst ein relevantes Kriterium. Vergleiche die Ausgabe mit dem Ergebnis einer unabhängig implementierten Funktion. Temperatureinstellungen verändern die Verteilung der Kandidaten, beheben aber keine fehlende Information. Ein niedriger Temperaturwert reduziert häufig die Variation, macht den Text jedoch nicht automatisch wahr oder plattformübergreifend deterministisch. Dokumentiere bei Tests auch Modellrevision, Decoder-Einstellungen und die verwendete Eingabestruktur.

## Verständnisfrage mit Musterlösung

Berechne die Verteilung für gleiche Logits. Lösung: jedes der drei Tokens erhält 1/3; eine niedrigere positive Temperatur ändert daran nichts.

## Vertiefungsaufgabe

Vergleiche drei Antworten auf dieselbe Frage mit einem bekannten Sollwert. Prüfe Fakten statt sprachlicher Sicherheit.

[Kapitelübersicht und Quellen](README.md)
