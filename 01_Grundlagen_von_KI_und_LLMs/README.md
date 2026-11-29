# 01 – Grundlagen von KI und LLMs

## Vom Text zur Modellantwort

Die zentrale Trennung ist Training versus Inferenz. Im Training werden Modellparameter durch Gradienten verändert. Bei Inferenz wird aus einer gegebenen Sequenz eine Vorhersage erzeugt; auch eine lange Unterhaltung ist deshalb normalerweise kein Training. Ein Modell kann durch Beispiele im Kontext sein Verhalten ändern, ohne seine Parameter anzupassen. Dieses In-Context Learning ist temporär und hängt vom bereitgestellten Kontext ab.

Betrachte einen Decoderblock mit einer Eingabematrix X der Form [n, d_model]. Durch gelernte Projektionen entstehen Q, K und V; für einen Attention-Head haben diese die Form [n, d_head]. Die Multiplikation QKᵀ ergibt eine Matrix [n, n], die für jede Position die Kompatibilität zu anderen Positionen beschreibt. Nach Skalierung, Maske und Softmax werden die Value-Vektoren gewichtet. Mehrere Heads können verschiedene Beziehungen abbilden. Anschließend transformieren Feedforward-Schichten die Repräsentationen positionsweise. Normalisierung und Residualverbindungen stabilisieren den Informationsfluss. Die endgültige Projektion auf das Vokabular liefert Logits. Bei modernen Modellen können Positionskodierung, Normalisierung, Attention-Varianten und Feedforward-Architektur abweichen.

Die Ausgabe entsteht nicht als fertiges Dokument. Nach jedem generierten Token wird die Sequenz erweitert. Die Runtime kann Schlüssel und Werte früherer Positionen wiederverwenden. Die Zeit bis zum ersten Token (TTFT) enthält unter anderem Warteschlange, Tokenisierung und Prefill; die anschließende Zeit pro Token wird durch Decode bestimmt. Eine vergleichbare Messung trennt beide Phasen und kontrolliert Eingabelänge, Ausgabelänge und Batchgröße. Der KV-Cache erhöht den Speicherbedarf auch dann, wenn das Modell vollständig in den GPU-Speicher passt. Die Speicherformel im Modul 1.3 ist ein Modell für konventionelle Attention, keine universelle Hardware-Kaufempfehlung.

Ein zweiter zentraler Punkt ist Kalibrierung. Wahrscheinlichkeiten beschreiben modellierte Tokenverteilungen, keine gesicherte Wahrscheinlichkeit für die Richtigkeit einer ganzen Aussage. Für technische Systeme ist eine überprüfbare Antwort mit Datenbelegen wertvoller als sprachliche Überzeugungskraft. Ein Modellbenchmark benötigt daher bekannte Sollwerte, kontrollierte Parameter und mehrere Wiederholungen.

## Architekturübersicht

```mermaid
flowchart TD
    Text --> Tokenizer --> Prefill --> Decode --> Ausgabe
    Decode --> Cache
    Cache --> Decode
```

## Lernmodule

- [1.1 Sprachmodelle](01_Sprachmodelle.md)
- [1.2 Tokenisierung](02_Tokenisierung.md)
- [1.3 Kontextfenster](03_Kontextfenster.md)
- [1.4 Reasoning](04_Reasoning.md)
- [1.5 Quantisierung](05_Quantisierung.md)
- [1.6 Lokal oder Cloud](06_Lokal_oder_Cloud.md)

## Kapitelprojekt



Erstelle ein Modell-Benchmark mit 20 festen Aufgaben und dokumentiere Modell-ID, Quantisierung, Kontext und Sollantworten.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://arxiv.org/abs/1706.03762

- https://docs.ollama.com/api/introduction

- https://lmstudio.ai/docs/developer
