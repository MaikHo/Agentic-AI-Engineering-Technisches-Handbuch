# 1.2 Tokenisierung

## Technische Grundlagen und Funktionsweise

Tokenisierung übersetzt Zeichenfolgen in Modell-IDs. BPE lernt häufige Symbolpaare durch wiederholtes Zusammenführen; andere Verfahren nutzen beispielsweise Unigram-Modelle. Ein Token ist weder zwingend ein Wort noch ein Zeichen. Das Chat-Template ergänzt Rollenmarkierungen und Sondertokens, bevor der Modellserver die Eingabe verarbeitet.

## Durchgerechnetes oder praktisches Beispiel

Der Text `ab ab` könnte bei einem fiktiven Vokabular als drei Tokens `ab`, Leerzeichen, `ab` kodiert werden. Ein anderes Vokabular kann Leerzeichen und Wort zusammenfassen. Identische Zeichenanzahl bedeutet daher nicht identische Kosten.

## Architekturentscheidungen, Grenzen und Risiken

Tokenizer und Modell müssen zusammenpassen. Zeichenbasierte Schätzungen taugen nur für Vorplanung; für Grenzfälle den tatsächlichen Tokenizer des Modells einsetzen.

## Technische Vertiefung

### Wie ein Vokabular entsteht

Bei Byte Pair Encoding startet das Lernverfahren mit einer Menge elementarer Symbole, zählt benachbarte Paare und fasst häufig vorkommende Paare wiederholt zu neuen Symbolen zusammen. Während der späteren Inferenz wird das gelernte Vokabular nicht neu trainiert. Stattdessen werden Textabschnitte anhand der gespeicherten Regeln zerlegt. Byte-basierte Varianten können unbekannte Zeichen über Bytefolgen repräsentieren; andere Tokenizer verwenden unterschiedliche Normalisierungs- und Fallbackregeln. Deshalb können Leerzeichen, Unicode-Komposition, Einrückungen, URLs und Quellcode sehr unterschiedliche Tokenzahlen ergeben. Ein Umlaut muss beispielsweise nicht als einzelnes Token vorliegen. Die Zahlenwerte der Token-IDs selbst besitzen keine sprachliche Bedeutung; sie sind Indizes in Modellmatrizen.

Eine Chat-Nachricht wird typischerweise nicht als rohes JSON in das Modell eingespeist. Der Server verwendet ein Chat-Template, um Nachrichtenrollen, Tooldefinitionen und Trennzeichen in die vom Modell erwartete Form zu bringen. Falsche Templates können daher selbst bei intaktem Modell zu Rollenverwechslungen oder unbrauchbaren Tool Calls führen. Ein API-Adapter sollte nicht zusätzlich ein bereits serverseitig angewendetes Template hinzufügen.

### Praktischer Grenzfall

Vergleiche für einen konkreten Tokenizer einen natürlichen Satz, eine UUID, einen JSON-Block und dieselben Informationen als kurze Tabelle. Miss jeweils Textlänge in UTF-8-Bytes, Anzahl Unicode-Codepoints und Anzahl Tokens. Die drei Messgrößen beantworten unterschiedliche Fragen: Dateigröße, Zeichenverarbeitung und Inferenzbudget. Verwende hierfür den echten Modelltokenizer oder die vom Provider zurückgegebenen Nutzungsdaten. Bei Streaming darf ein einzelnes Tokenfragment nicht als vollständiges Zeichen oder JSON-Dokument behandelt werden: Der Transport kann Text beliebig aufteilen. Erst der Decoder beziehungsweise Parser setzt die Fragmente zusammen.

**Entscheidung:** Für eine grobe UI-Anzeige genügt eine Schätzung; für die Zulassung eines Requests nahe dem Kontextlimit ist ein Sicherheitsabstand erforderlich. Referenz: [Hugging Face Tokenizer-Dokumentation](https://huggingface.co/docs/transformers/main/tokenizer_summary).

## Technische Diagnose und Entscheidung

**Diagnose: Ein Request mit scheinbar kurzer Datei überschreitet das Kontextlimit.** Kontrolliere nicht nur den sichtbaren Text, sondern die vollständige serialisierte Nachrichtenfolge einschließlich Tool-Schemata, Rollenmarkierungen und bisheriger Ergebnisse. Ein wiederholtes JSON-Feld mit langer Beschreibung kann in jeder Anfrage erneut vorkommen. Prüfe außerdem, ob der Client ein zusätzliches Chat-Template angewendet hat. Für einen neuen Provider sollte ein Satz kurzer Testeingaben mit erwarteten Tokenzahlen gespeichert werden. Wenn die Anwendung dieselben Zeichen nach einer Normalisierung anders tokenisiert, muss diese Abweichung nachvollziehbar sein. Bei dateibasierten Aufgaben ist eine Vorschau mit Bytezahl und tatsächlich gemessener Tokenzahl hilfreich. Die Begrenzung auf eine bestimmte Anzahl Zeichen ist keine verlässliche Ersatzmaßnahme für das Modellbudget.

## Verständnisfrage mit Musterlösung

Warum ist ein deutscher Text nicht zwingend gleich teuer wie seine englische Übersetzung? Lösung: Segmentierung hängt von Vokabular und Trainingsverteilung ab.

## Vertiefungsaufgabe

Miss denselben deutschen Text und JSON mit dem Tokenizer des tatsächlich eingesetzten Modells.

[Kapitelübersicht und Quellen](README.md)
