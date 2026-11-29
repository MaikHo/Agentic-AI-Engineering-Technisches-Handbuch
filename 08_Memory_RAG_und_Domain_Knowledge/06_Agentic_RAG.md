# 8.6 Agentic RAG

## Technische Grundlagen und Funktionsweise

Agentic RAG lässt ein Modell Suchstrategien und Folgeabfragen wählen. Ein klassisches RAG-System ruft dagegen typischerweise einmal eine feste Suchpipeline auf. Agentische Varianten können Fragen zerlegen, Beleglücken erkennen und gezielt weitere Quellen suchen.

## Durchgerechnetes oder praktisches Beispiel

Eine Frage verlangt Vergleich zweier Richtlinien. Der Agent sucht beide separat, extrahiert Versionsdatum und relevante Klauseln und fordert fehlende Belege an. Der Host begrenzt Suchrunden.

## Architekturentscheidungen, Grenzen und Risiken

Flexible Suche kann mehr Quellen erschließen, aber auch irrelevante Schleifen und Kosten verursachen. Belegprüfung muss vom generierten Antworttext getrennt werden.

## Technische Vertiefung

### Retrieval als dynamische Entscheidung

Ein klassisches RAG-System ruft einmal relevante Dokumentabschnitte ab und erzeugt daraus eine Antwort. Agentic RAG erweitert diesen Ablauf um modellgestützte Entscheidungen über weitere Suche, andere Quellen oder Teilfragen. Beispielsweise zerlegt ein Agent die Frage nach einer API-Änderung in aktuelle Spezifikation, betroffene Implementierung und Migrationsempfehlung. Er kann nach dem ersten Abruf erkennen, dass eine bestimmte Quelle fehlt, und eine präzisere Suche ausführen. Das erhöht Flexibilität, aber auch Latenz und Fehlerfläche.

```mermaid
flowchart TD
 Q[Frage] --> P[Suchplan]
 P --> R[Begrenztes Retrieval]
 R --> V{Belege ausreichend?}
 V -->|Ja| A[Antwort mit Quellen]
 V -->|Nein und Budget vorhanden| P
 V -->|Nein und Budget erschöpft| U[Unsicherheit melden]
```

Der Host muss Suchbudget, erlaubte Quellen, Zugriffsrechte und Abbruchkriterien festlegen. Ein Modellurteil, dass Belege ausreichend seien, ist kein alleiniger Qualitätsnachweis. Prüfe, ob zitierte Passagen tatsächlich existieren und ob sie die Aussagen stützen. Ein Quellenkonflikt wird transparent dargestellt, nicht durch eine unmarkierte Zusammenfassung verdeckt. Aktuelle und historische Versionen müssen unterscheidbar bleiben.

### Baseline und Evaluation

Beginne mit Hybrid Search und einem festen Reranking-Schritt. Ergänze agentische Suche nur für Fragen, bei denen die Baseline nicht genügend Belege findet. Vergleiche beide Varianten auf direkten Faktenfragen, Mehrschrittfragen und absichtlich nicht beantwortbaren Fragen. Erhebe Retrieval-Recall, Quellenkorrektheit, Antworttreue, Abstention-Rate und Gesamtkosten. Mehr Suchaufrufe können auch irrelevante Informationen und Prompt-Injection-Versuche in den Kontext bringen. Das System benötigt deshalb dieselbe externe Sicherheitskontrolle wie andere Agenten. Primärquelle zum grundlegenden RAG-Konzept: [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401).

## Technische Diagnose und Entscheidung

**Diagnose: Ein Agentic-RAG-System erzeugt viele Suchanfragen, findet aber keine belastbare Antwort.** Unterscheide zwischen einer unpräzisen Query, fehlender Quelle und fehlender Berechtigung. Wenn das relevante Dokument nicht im erlaubten Bestand vorhanden ist, können weitere ähnliche Suchanfragen das Problem nicht lösen. Der Agent sollte eine kontrollierte Enthaltung oder eine konkrete offene Frage ausgeben. Ein Quellenkonflikt erfordert eventuell gezielte Suche nach Version und Herausgeber, nicht eine zusätzliche allgemeine semantische Anfrage. Lege ein Suchbudget und Kriterien für ausreichende Evidenz fest. Teste absichtlich nicht beantwortbare Fragen sowie Fälle mit widersprüchlichen Dokumenten. Eine überzeugende Antwort ohne Beleg darf nicht als Erfolg bewertet werden. Vergleiche die Zusatzkosten dynamischer Suche mit einem einfachen Retrieval- und Reranking-Verfahren.

## Verständnisfrage mit Musterlösung

Was tun bei widersprüchlichen Quellen? Lösung: Version, Autorität und Geltungsbereich vergleichen und Konflikt offenlegen.

## Vertiefungsaufgabe

Begrenze Suchschritte auf drei und fordere belegte Aussagen oder eine explizite Nichtbeantwortung.

[Kapitelübersicht und Quellen](README.md)
