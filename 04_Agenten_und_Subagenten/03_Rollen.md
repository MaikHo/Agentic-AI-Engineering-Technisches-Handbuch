# 4.3 Rollen

## Technische Grundlagen und Funktionsweise

Rollen sind logische Verantwortlichkeiten wie Planer, Implementierer und Prüfer. Sie können durch unterschiedliche Prompts desselben Modells oder verschiedene Modelle umgesetzt werden. Rollen allein bieten keine Isolation; diese benötigt getrennte Kontexte, Rechte oder Prozesse.

## Durchgerechnetes oder praktisches Beispiel

Der Planer erzeugt eine Task-Liste, der Implementierer erhält eine Task, der Prüfer sieht den Diff und Akzeptanztests. Kein Prüfer darf die Tests unbemerkt abschwächen.

## Architekturentscheidungen, Grenzen und Risiken

Zusätzliche Rollen verursachen mehr Kontextübergaben und mögliche Informationsverluste. Ein einzelner Agent mit deterministischer Prüfung kann genügen.

## Technische Vertiefung

### Rollen sind nicht dasselbe wie getrennte Prozesse

Ein Agent mit der Rolle „Reviewer“ kann lediglich ein Modellaufruf mit anderen Anweisungen sein. Er kann aber auch als eigener Prozess, eigener Worker oder separate Sitzung implementiert werden. Diese Entscheidungen beeinflussen Kontextisolation, Ressourcen und Berechtigungen. Eine Rolle allein schafft keine Isolation. Zwei unterschiedlich benannte Agenten, die auf dasselbe ungeschützte Dateisystem und dieselben Zugangsdaten zugreifen, besitzen effektiv ähnliche Handlungsmöglichkeiten.

Bei einer sinnvollen Rollentrennung übernimmt der Planner die Aufgabenstrukturierung, ein Implementierer erstellt einen Patch und ein Reviewer bewertet diesen anhand der Anforderungen. Der Reviewer braucht den Patch, die relevanten Originaldateien und die Akzeptanzbedingungen; er benötigt normalerweise keine Schreibrechte auf den zu prüfenden Branch. Eine deterministische Testkomponente führt die freigegebenen Regressionstests aus. Damit werden generative Analyse und externe Verifikation getrennt.

### Vertrag zwischen Rollen

Beschreibe je Rolle Eingaben, erlaubte Aktionen, erwartete Artefakte und Abnahme. Eine Übergabe des Reviewers könnte `finding_id`, `severity`, `path`, `line`, `evidence` und `recommendation` enthalten. Schweregrad und Fundstelle sind zu validieren. Die nächste Rolle übernimmt nicht unkritisch alle Schlussfolgerungen. Halte insbesondere die Zuständigkeit für endgültige Entscheidungen explizit: Ein Implementierer sollte eine Anforderung nicht eigenmächtig ändern, nur weil sie schwer umzusetzen ist. Zu viele Rollen erhöhen dagegen Übergabeverluste, zusätzliche Modellkosten und Kommunikationsaufwand. Beginne mit einem Agenten plus externen Tests und trenne erst dann Rollen, wenn Messwerte oder Sicherheitsanforderungen den zusätzlichen Aufwand rechtfertigen.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Soll ein eigener Reviewer eingesetzt werden?** Wenn objektive Tests den gewünschten Vertrag vollständig prüfen, ist ein zusätzlicher Modellreview möglicherweise nicht wirtschaftlich. Bei komplexen Änderungen kann eine zweite Perspektive jedoch Architekturprobleme oder fehlende Randfälle erkennen. Der Reviewer erhält nur notwendige Belege und keine Schreibrechte, wenn sein Auftrag ausschließlich Analyse ist. Vergleiche Befunde mit einem menschlich geprüften Referenzsatz. Miss sowohl gefundene echte Fehler als auch Fehlalarme. Ein zusätzlicher Agent, der regelmäßig unzutreffende Änderungen fordert, erhöht die Nacharbeitsquote. Alternativ kann dasselbe Modell in einer unabhängigen Sitzung mit anderem Kontext prüfen. Entscheidend sind Informationsisolation, objektive Abnahme und die tatsächliche Verbesserung der Ergebnisse.

## Verständnisfrage mit Musterlösung

Ist ein neuer Systemprompt ein neuer Prozess? Lösung: nein, das ist eine getrennte Architekturentscheidung.

## Vertiefungsaufgabe

Gib einem Reviewer ausschließlich lesende Tools und eine strukturierte Liste von Findings als Ausgabe.

[Kapitelübersicht und Quellen](README.md)
