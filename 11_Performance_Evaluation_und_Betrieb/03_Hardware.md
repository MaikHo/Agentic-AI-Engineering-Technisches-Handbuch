# 11.3 Hardware

## Technische Grundlagen und Funktionsweise

Inferenzleistung hängt von Speicherbandbreite, Rechenleistung, Modellgröße, Batch und Kontext ab. Prefill ist oft rechenintensiver, Decode kleiner Batches häufig bandbreitenlimitiert. KV-Cache und Parallelität konkurrieren um Speicher.

## Durchgerechnetes oder praktisches Beispiel

Ein Modell benötigt 18 GiB Gewichte und pro aktiver Sequenz 4 GiB Cache. Bei 32 GiB Speicher passen theoretisch drei solcher Sequenzen mit 2 GiB Rest; Runtime-Overhead kann diese Grenze reduzieren.

## Architekturentscheidungen, Grenzen und Risiken

Höhere Parallelität steigert Durchsatz, kann aber die Einzellatenz verschlechtern. CPU-Offloading vermeidet OOM auf Kosten von Datenbewegung.

## Technische Vertiefung

### Inferenz und Hardwareengpässe

Beim Prefill werden viele Eingabetokens gemeinsam verarbeitet. Das erlaubt große Matrixoperationen und kann verfügbare Recheneinheiten gut auslasten. Beim autoregressiven Decode muss für jedes neue Token ein weiterer Modellschritt erfolgen. Bei kleinen Batches dominiert häufig das Laden der Modellgewichte aus dem Speicher. Die tatsächlich erzielbare Geschwindigkeit hängt unter anderem von Speicherbandbreite, Kernelimplementierung, Quantisierung, Batchgröße, Kontextlänge und Modellarchitektur ab. Mixture-of-Experts-Modelle besitzen zusätzlich Unterschiede zwischen Gesamtparametern und pro Token aktivierten Parametern; nicht aktive Gewichte können trotzdem Speicher benötigen.

Eine grobe obere Grenze für einen bandbreitenlimitierten Decode-Schritt erhält man durch Speicherbandbreite geteilt durch pro Schritt geladene Bytes. Bei 400 GB/s und 10 GB gelesenen Gewichten wären theoretisch 40 Schritte pro Sekunde möglich, wenn weitere Speicherzugriffe und Rechenoperationen ignoriert werden. Dieser Wert ist keine reale Benchmark-Prognose. Caches, KV-Zugriffe, Batching und Kerneloverhead verändern ihn. Bei mehreren gleichzeitig bedienten Sequenzen können Gewichte gemeinsam genutzt werden, wodurch der aggregierte Durchsatz steigt, während die Latenz einzelner Anfragen zunimmt.

### Kapazitätsplanung

Erfasse zuerst Gewichtsspeicher, KV-Cache pro Sequenz, temporäre Tensoren und Runtime-Reserve. Teste danach mehrere Kontextlängen und Parallelitätsstufen. Miss Time to First Token, Inter-Token-Latenz, Gesamtzeit, Durchsatz, Peak-Speicher und Fehlerquote. Bei einem Modell mit CPU-Offloading müssen Transfers und CPU-Speicherbandbreite berücksichtigt werden. Ein System, das eine einzelne Anfrage schnell bearbeitet, kann bei mehreren Nutzern dennoch lange Warteschlangen erzeugen. Setze Admission Control und maximale aktive Sequenzen anhand gemessener Werte statt anhand der theoretischen VRAM-Kapazität.

## Technische Diagnose und Entscheidung

**Diagnose: Die GPU-Auslastung ist hoch, aber Anfragen reagieren langsam.** Eine hohe Auslastungsanzeige allein erklärt den Engpass nicht. Vergleiche Queueing-Zeit, Prefill-Dauer und Decode-Geschwindigkeit. Wenn die Wartezeit dominiert, kann die Zahl gleichzeitig angenommener Aufgaben zu hoch sein. Wenn lange Eingaben den Prefill verlängern, ist bessere Kontextauswahl sinnvoll. Niedrige Decode-Geschwindigkeit kann durch Speicherbandbreite, Offloading oder ungünstige Kernel verursacht werden. Führe eine Messreihe mit identischem Modell und verschiedenen Kontextlängen durch. Wiederhole sie bei mehreren Parallelitätsstufen. Miss Peak-Speicher und Fehlerquote, nicht nur durchschnittliche Tokens pro Sekunde. Leite aus dem gewünschten Service-Level eine sinnvolle Kapazitätsgrenze ab. Eine maximale theoretische Auslastung ist nicht notwendigerweise die beste Einstellung für interaktive Anwendungen mit kurzen Antwortzeiten.

## Verständnisfrage mit Musterlösung

Was passiert bei doppeltem Kontext? Lösung: unter Vollattention verdoppelt sich der KV-Cache pro Sequenz, nicht der Gewichtsspeicher.

## Vertiefungsaufgabe

Miss Time to First Token, Decode-Tokens/s, Peak-Speicher und p95-Latenz bei 1, 2 und 4 gleichzeitigen Anfragen.

[Kapitelübersicht und Quellen](README.md)
