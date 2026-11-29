# 11.5 Evaluation

## Technische Grundlagen und Funktionsweise

Evaluation misst Qualität anhand definierter Aufgaben und Kriterien. Für Retrieval sind Recall@k und Ranking-Metriken relevant; bei Agenten zusätzlich Erfolgsrate, Kosten, Tool-Fehler und Policy-Verstöße. Wiederholungen quantifizieren stochastische Schwankung.

## Durchgerechnetes oder praktisches Beispiel

Bei 40 Aufgaben bestehen 30; Erfolgsrate 75 %. Vergleiche Modelle auf denselben Aufgaben und erfasse zusätzlich Tokenverbrauch und unerlaubte Aktionsversuche.

## Architekturentscheidungen, Grenzen und Risiken

Ein LLM-as-Judge kann Verzerrungen haben; kalibriere ihn mit menschlicher oder deterministischer Bewertung. Benchmarks dürfen nicht in den Testprompts verraten werden.

## Technische Vertiefung

### Reproduzierbare Bewertung stochastischer Systeme

Eine Evaluation beginnt mit einem repräsentativen Datensatz, einer klaren Aufgabe und einem Bewertungsverfahren. Für Coding-Agenten können Aufgaben durch Tests und Scope-Prüfung bewertet werden; für Retrieval gibt es bekannte relevante Belege; für freie Texte werden Rubriken und gegebenenfalls menschliche Bewertungen benötigt. Die Bewertungsdimensionen sollten getrennt bleiben: fachlicher Erfolg, Quellenkorrektheit, Sicherheitsverstöße, Latenz und Kosten. Ein gewichteter Gesamtscore kann wichtige Probleme verdecken, wenn ein hoher Textqualitätsscore einen Sicherheitsfehler kompensiert.

Bei Retrieval misst Recall@k den Anteil relevanter Dokumente, der unter den ersten k Ergebnissen erscheint. Precision@k misst den relevanten Anteil dieser k Ergebnisse. MRR bewertet die Position des ersten relevanten Ergebnisses. Für einen einzelnen Task mit drei relevanten Dokumenten, von denen zwei unter den ersten fünf Treffern liegen, beträgt Recall@5 2/3 und Precision@5 2/5. Für generative Antworten sind diese Werte allein nicht ausreichend: Der Generator kann aus korrekten Belegen eine falsche Schlussfolgerung ziehen.

### Versuchsdesign

Verwende denselben Aufgabenbestand, dieselben Toolrechte und möglichst dieselben Umgebungsbedingungen für alle verglichenen Modelle. Wiederhole Läufe, um Varianz sichtbar zu machen. Bei 30 Erfolgen in 40 unabhängigen Versuchen beträgt die beobachtete Erfolgsrate 75 Prozent; die Unsicherheit bleibt bei dieser Stichprobengröße erheblich. Nutze bei Bedarf Konfidenzintervalle und gepaarte Vergleiche auf denselben Aufgaben. Vermeide Testdaten, die bereits zur Promptoptimierung genutzt wurden. Ein LLM-as-Judge kann Bewertungen skalieren, sollte jedoch gegen menschliche oder deterministische Urteile kalibriert werden. Dokumentiere auch nicht beantwortbare Aufgaben, bei denen eine begründete Enthaltung korrekt ist.

## Technische Diagnose und Entscheidung

**Diagnose: Ein neues Modell gewinnt im Benchmark, verschlechtert aber reale Ergebnisse.** Prüfe die Repräsentativität der Aufgaben. Ein Benchmark mit kurzen Einzelfragen kann wenig über lange Tool-Workflows aussagen. Eine hohe Durchschnittsbewertung kann seltene, aber schwerwiegende Fehler verdecken. Teile den Testbestand nach Aufgabenart und Schwierigkeit auf, beispielsweise Faktenfragen, Retrieval, strukturierte Ausgaben, Codeänderungen und nicht beantwortbare Fälle. Verwende für sicherheitskritische Funktionen separate harte Gates. Vergleiche beide Modelle anhand derselben Aufgaben und dokumentiere auch Fälle, in denen Ergebnisse voneinander abweichen. Ein menschlicher Stichprobenreview hilft, fehlerhafte automatische Bewertungen zu erkennen. Halte die für Promptentwicklung verwendeten Aufgaben getrennt von der endgültigen Abnahme. So wird verhindert, dass das System lediglich bekannte Beispiele besser löst, ohne die gewünschte allgemeine Fähigkeit zu verbessern.

## Verständnisfrage mit Musterlösung

Ein Modell erzielt 90 % Erfolg, verletzt aber eine Sicherheitsregel. Lösung: Sicherheit separat als Gate behandeln, nicht mit Erfolg verrechnen.

## Vertiefungsaufgabe

Führe dieselben 30 Aufgaben mit zwei Modellversionen aus. Vergleiche Passrate, unerlaubte Aktionen und manuelle Reviewzeit.

[Kapitelübersicht und Quellen](README.md)
