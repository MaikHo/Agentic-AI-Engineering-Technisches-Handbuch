# 1.5 Quantisierung

## Technische Grundlagen und Funktionsweise

Quantisierung bildet hochpräzise Gewichte auf weniger Bits ab. Bei linearer affiner Quantisierung gilt näherungsweise w = scale × (q − zero_point). Gruppenweise Skalierung reduziert Fehler bei unterschiedlich verteilten Gewichten; Ausreißer können höhere Präzision erfordern. Gewichtsspeicher und Rechenpräzision sind unterschiedliche Größen.

## Durchgerechnetes oder praktisches Beispiel

8 Milliarden Gewichte in FP16 benötigen theoretisch 16 GB dezimal; 4 Bit benötigen 4 GB plus Skalen, Metadaten und gegebenenfalls höherpräzise Tensoren. Dequantisierung kann während Matrixoperationen erfolgen.

## Architekturentscheidungen, Grenzen und Risiken

Ein kleineres Modell in hoher Präzision kann besser oder schlechter als ein größeres quantisiertes Modell abschneiden. Hardwarekernels und Speicherbandbreite entscheiden über Geschwindigkeit.

## Technische Vertiefung

### Quantisierung auf Tensor-Ebene

Die Bitzahl eines quantisierten Modells ist nur eine grobe Kennzahl. Ein Tensor wird beispielsweise in Gruppen aufgeteilt, für die jeweils ein Skalierungsfaktor gespeichert wird. Bei symmetrischer Quantisierung wird der Wertebereich um null abgebildet; asymmetrische Verfahren können einen zusätzlichen Nullpunkt speichern. Große Ausreißer in einer Gruppe erhöhen die Schrittweite und verschlechtern die Auflösung für kleine Werte. Verfahren wie GPTQ oder AWQ verwenden Informationen über das Modellverhalten beziehungsweise Aktivierungen, um die Fehler wichtiger Gewichte zu begrenzen. Die konkrete Implementierung bestimmt, welche Tensoren quantisiert werden und wie die Kernel Daten laden.

Gewichtsquantisierung reduziert zunächst die Speicherbandbreite und den Platz für die Modellparameter. Aktivierungsquantisierung und KV-Cache-Quantisierung sind separate Optimierungen. Ein 4-Bit-Modell muss also nicht sämtliche Operationen in 4 Bit rechnen. Es kann Gewichte während der Matrixmultiplikation in eine höhere Präzision überführen oder spezielle Integer-Kernel verwenden. Ohne passende Hardwareunterstützung kann die zusätzliche Konvertierung einen Geschwindigkeitsgewinn teilweise aufheben.

### Auswahl nach Messwerten

Ein 7B-Modell benötigt idealisiert bei vier Bit 3,5 GB Gewichtsspeicher. Bei einer Gruppengröße von 32 und einem zusätzlichen 16-Bit-Skalierungswert entsteht allein durch diese Skalen ein Zusatzbedarf von 7 Milliarden / 32 × 2 Byte, also rund 438 MB. Dies ist ein didaktisches Modell, keine Aussage über ein bestimmtes Dateiformat. Miss anschließend realen Speicherbedarf, Prefill-Latenz, Tokens pro Sekunde und Aufgabenqualität bei identischer Kontextlänge. Bei Tool Calling sind ungültige Argumente ein wichtiger Qualitätsindikator. Nicht nur Textflüssigkeit messen. Referenz: [Quantization – Transformers](https://huggingface.co/docs/transformers/main/quantization/overview).

## Technische Diagnose und Entscheidung

**Diagnose: Eine kleinere Modelldatei verbessert die Geschwindigkeit kaum.** Miss, ob wirklich derselbe Ausführungspfad verwendet wird. Ein Quantisierungsformat kann andere Kernel erfordern; manche Tensoren verbleiben in hoher Präzision. Falls das ursprüngliche Modell bereits vollständig im schnellen Speicher liegt, kann zusätzliche Dequantisierung einen Teil des Vorteils aufheben. Wenn dagegen die größere Variante auf CPU-Speicher ausgelagert werden muss, kann eine passende Quantisierung einen erheblichen Unterschied machen. Für einen fairen Vergleich müssen Kontext, Batch, Ausgabelänge und Warm-up gleich sein. Bewerte außerdem Aufgaben, bei denen kleine numerische oder semantische Abweichungen relevant sind, beispielsweise strukturierte Tool-Aufrufe. Ein einzelnes gelungenes Chat-Beispiel reicht nicht für eine Quantisierungsentscheidung.

## Verständnisfrage mit Musterlösung

Berechne die ideale Gewichtsgröße eines 20B-Modells bei 8 Bit. Lösung: 20 GB dezimal, ohne Overhead.

## Vertiefungsaufgabe

Vergleiche zwei Quantisierungen bei identischem Prompt, Kontext und Hardware; erfasse Qualität, Peak-Speicher und Tokens pro Sekunde.

[Kapitelübersicht und Quellen](README.md)
