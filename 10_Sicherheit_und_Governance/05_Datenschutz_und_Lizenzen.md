# 10.5 Datenschutz und Lizenzen

## Technische Grundlagen und Funktionsweise

Datenschutz beginnt mit Dateninventar, Zweckbindung und Minimierung. Für KI-Systeme sind Prompts, Embeddings, Logs und Tool-Ergebnisse relevante Datenflüsse. Lizenzen für Code, Modelle, Daten und Ausgaben können unterschiedliche Bedingungen besitzen.

## Durchgerechnetes oder praktisches Beispiel

Dokumentiere für jedes System, welche Daten verarbeitet, gespeichert und an Dienstleister übertragen werden. Prüfe Löschfristen, Zugriffsrechte und Lizenzbedingungen jeder eingesetzten Komponente.

## Architekturentscheidungen, Grenzen und Risiken

Lokale Verarbeitung erleichtert Kontrolle, ersetzt aber keine rechtliche oder organisatorische Bewertung. Eine Modelllizenz beantwortet nicht automatisch Fragen zu Trainingsdaten oder Outputs.

## Technische Vertiefung

### Datenlebenszyklus und Nutzungsrechte

Datenschutz in Agentensystemen betrifft die gesamte Verarbeitung: Eingangsdaten, Dokumentenimport, Embeddings, Modellrequests, Tool-Ausgaben, Logs, Caches und Backups. Eine Datenflussanalyse zeigt, welche Stellen personenbezogene oder vertrauliche Inhalte erhalten. Datenminimierung bedeutet, nur notwendige Informationen zu verarbeiten. Bei einer Supportanfrage muss beispielsweise nicht die vollständige Kundendatenbank in den Kontext gelangen. Pseudonymisierung kann Risiken reduzieren, bedeutet aber nicht automatisch, dass Daten anonym sind.

Für personenbezogene Daten müssen Verantwortlichkeiten, zulässiger Zweck, Rechtsgrundlage, Aufbewahrung und Betroffenenrechte geprüft werden. Diese Anforderungen hängen vom rechtlichen und organisatorischen Kontext ab. Ein lokales System ist nicht allein deshalb datenschutzkonform, weil keine Cloud verwendet wird. Ein gehosteter Dienst benötigt zusätzlich eine Prüfung der Vertrags- und Datenverarbeitungsbedingungen. Dieses Handbuch ersetzt keine rechtliche Einzelfallberatung.

### Lizenzen getrennt bewerten

Die Lizenz eines Agenten-Clients, die Lizenz seiner Abhängigkeiten, die Modelllizenz und die Rechte an Trainings- oder Retrievaldaten sind verschiedene Fragen. Ein frei verfügbares Gewichtspaket ist nicht zwingend unter einer Open-Source-Lizenz nutzbar. Manche Lizenzen verlangen Hinweise, Quellcodebereitstellung oder andere Bedingungen; modellbezogene Nutzungsregeln können zusätzliche Einschränkungen enthalten. Dokumentiere die konkrete Version, Lizenzquelle und geplante Verwendungsform. Prüfe auch, ob generierte Artefakte Bestandteile fremder lizenzierter Inhalte enthalten.

**Praktische Abnahme:** Wähle einen Testdatensatz und verfolge ihn vom Import über den Index bis zu Logs und Modellrequest. Prüfe, ob ein Lösch- oder Sperrvorgang alle relevanten aktiven Speicher berücksichtigt und wie Backups behandelt werden. Erstelle für jede externe Komponente eine dokumentierte Freigabe. Rechtsquelle zur Orientierung: [DSGVO – EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Eine Wissensplattform soll Dokumente mit unterschiedlichen Nutzungsbedingungen aufnehmen.** Erfasse zunächst Herkunft, Rechteinhaber, geplanten Zweck und zulässigen Benutzerkreis. Nicht jedes Dokument darf in eine gemeinsam genutzte Datenbank übernommen oder an einen externen Modellprovider übermittelt werden. Auch extrahierte Abschnitte und gespeicherte Vektoren gehören zur Datenverarbeitung. Verknüpfe Zugriffsregeln mit den Quelldokumenten und halte fest, welche Daten zu welchem Dienst übertragen werden dürfen. Prüfe separat die Lizenzen der verwendeten Modelle, Bibliotheken und Erweiterungen. Ein technisches Konzept sollte eine Freigabeentscheidung unterstützen, nicht eigenständig juristische Zulässigkeit behaupten. Bei unklaren Bedingungen kann die betreffende Quelle zunächst ausgeschlossen werden. Dokumentiere Lösch- und Sperrprozesse sowie die Behandlung älterer Indexversionen, damit eine entzogene Quelle nicht über Umwege wieder erscheint.

## Verständnisfrage mit Musterlösung

Sind Embeddings grundsätzlich anonym? Lösung: nein, sie können Informationen über Ausgangsdaten enthalten und müssen risikobasiert behandelt werden.

## Vertiefungsaufgabe

Dokumentiere Datenkategorien, Anbieter, Löschfristen und Lizenz der Gewichte sowie der Runtime; hole bei Bedarf Rechtsprüfung ein.

[Kapitelübersicht und Quellen](README.md)
