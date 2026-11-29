# 1.6 Lokal oder Cloud

## Technische Grundlagen und Funktionsweise

Bei lokaler Inferenz laufen Modellgewichte und Rechenoperationen auf eigener Hardware; bei gehosteter Inferenz wird eine Anfrage an einen externen Dienst übertragen. Der Agent-Host kann unabhängig vom Modellserver lokal oder entfernt laufen. Datenflüsse umfassen auch Tool-Aufrufe, Logs, Telemetrie und Embeddings.

## Durchgerechnetes oder praktisches Beispiel

Zeichne für eine Dokumentenfrage vier Komponenten: Client, Modellserver, Suchindex, Dokumentenspeicher. Prüfe für jede Verbindung, ob vertraulicher Text übertragen wird. Ein lokal laufender Client mit Cloudmodell sendet möglicherweise vollständige Auszüge nach außen.

## Architekturentscheidungen, Grenzen und Risiken

Lokal bedeutet nicht automatisch sicher oder billiger. Betrieb, Updates, Strom, Hardwareauslastung und Zugriffsrechte gehören in die Bewertung. Cloud kann Lastspitzen abfangen, erfordert aber geeignete Verträge und Datenkontrollen.

## Technische Vertiefung

### Datenfluss statt Marketingkategorien

Eine Deployment-Entscheidung umfasst mindestens den Agent-Host, die Inferenz, den Retrievaldienst, das persistente Gedächtnis und die Werkzeuge. Diese Komponenten müssen nicht am selben Ort laufen. Ein lokal bereitgestellter Modellserver kann eine öffentliche API besitzen; ein Cloud-Agent kann über einen isolierten Worker auf ein privates Repository zugreifen. Relevant sind daher die tatsächlichen Netzwerkverbindungen, Identitäten und Aufbewahrungsregeln. Auch ein externer Embedding-Dienst verarbeitet Dokumenttexte und kann eine bislang nicht berücksichtigte Datenübertragung darstellen.

| Kriterium | Eigene Inferenz | Gehostete Inferenz |
|---|---|---|
| Kapazität | durch eigene Hardware begrenzt | Dienstlimits und Quoten |
| Kostenmodell | Investition, Strom, Wartung | oft Nutzung oder reservierte Kapazität |
| Modellwechsel | Download und Speicherbedarf | API- und Versionsverhalten |
| Datenschutz | eigene Infrastruktur absichern | zusätzlich Verträge und Datenverarbeitung prüfen |
| Verfügbarkeit | eigener Betriebsaufwand | Abhängigkeit vom Provider |

### Architekturentscheidung

Ein hybrider Router kann öffentliche Dokumente an einen gehosteten Dienst und vertrauliche Inhalte an eine freigegebene lokale Inferenz leiten. Die Datenklassifikation muss außerhalb der Modellentscheidung erfolgen oder mindestens unabhängig bestätigt werden. Im Fehlerfall darf der Router nicht auf einen unzulässigen Endpunkt wechseln. Verhindere unkontrollierten Netzwerkausgang durch Infrastrukturregeln, nicht allein durch einen Prompt. Prüfe bei lokaler Inferenz zudem Bind-Adresse, TLS beziehungsweise Reverse Proxy, Authentifizierung, Zugriff auf Modellverzeichnisse und Logrotation. Ein öffentlich erreichbarer Modellserver ohne Authentifizierung kann von Dritten zur Ressourcenerschöpfung genutzt werden. Der praktische Abnahmetest besteht aus einer dokumentierten Netzwerkanalyse aller Komponenten sowie einem Test mit abgeschaltetem externen Zugang. Er muss zeigen, welche Funktionen tatsächlich offline verfügbar bleiben.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Eine Organisation möchte interne Dokumente durchsuchen und öffentliche Texte erstellen.** Zeichne zunächst zwei getrennte Datenflüsse. Interne Dokumente und ihre Embeddings bleiben in einer freigegebenen Umgebung; öffentliche Textaufgaben können einen anderen Modellprovider verwenden. Bestimme, welche Komponenten Zugriff auf beide Klassen erhalten, und verhindere unkontrollierte Vermischung in Caches oder Gesprächshistorien. Ein gemeinsamer Agent-Host muss den Datenkontext eines Requests vollständig berücksichtigen, nicht nur die aktuelle Frage. Wenn vorherige Nachrichten vertrauliche Auszüge enthalten, darf ein späterer Providerwechsel diese nicht übertragen. Bei einem Provider-Ausfall muss das System gegebenenfalls auf eine Funktion verzichten. Teste den tatsächlich ausgehenden Datenverkehr mit künstlichen Markierungen und dokumentiere, welche Dienste die markierten Daten erhalten.

## Verständnisfrage mit Musterlösung

Ist ein lokales Modell mit externem Suchtool vollständig offline? Lösung: nein, das Tool kann Daten übertragen.

## Vertiefungsaufgabe

Erstelle eine Matrix für Datenklasse, Modellqualität, Latenz, Kosten und Ausfallstrategie.

[Kapitelübersicht und Quellen](README.md)
