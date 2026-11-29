# 11.6 Kosten

## Technische Grundlagen und Funktionsweise

Kosten entstehen aus Eingabe, Ausgabe, Cache, Tools, Infrastruktur und menschlicher Prüfung. Bei lokalen Systemen zählen Hardwareabschreibung, Energie und Betrieb. Ein Budget sollte pro Task, Nutzer und Zeitraum begrenzt sein.

## Durchgerechnetes oder praktisches Beispiel

Hypothetisch kosten 100000 Eingabetokens zu 2 €/Mio. und 20000 Ausgabetokens zu 8 €/Mio. insgesamt 0,36 €. Tool- und Infrastrukturkosten fehlen in dieser Rechnung.

## Architekturentscheidungen, Grenzen und Risiken

Niedriger Tokenpreis garantiert keine günstige erfolgreiche Aufgabe, wenn viele Wiederholungen nötig sind. Vergleiche Kosten pro akzeptiertem Ergebnis.

## Technische Vertiefung

### Gesamtkosten pro fachlichem Ergebnis

Bei gehosteten Modellen entstehen häufig getrennte Kosten für Eingabe- und Ausgabetokens, gegebenenfalls Cache, Retrieval und weitere Dienste. Eine Agentenaufgabe kann viele Modellaufrufe umfassen. Deshalb ist die Kostenberechnung pro API-Aufruf allein nicht ausreichend. Addiere alle Aufrufe einschließlich fehlgeschlagener Versuche und Fallbacks. Ein günstiges Modell mit einer niedrigen Erfolgsrate kann pro akzeptiertem Ergebnis mehr kosten als ein teureres Modell mit zuverlässigerer Bearbeitung.

Für lokale Inferenz gehören Hardwareabschreibung, Strom, Kühlung, Administration und Auslastung in das Modell. Ein hypothetisches System mit 300 Watt durchschnittlicher Leistungsaufnahme benötigt bei zehn Stunden Betrieb 3 kWh. Bei einem angenommenen Strompreis von 0,30 €/kWh entstehen 0,90 € reine Stromkosten. Hardwareinvestition und Betriebsaufwand sind noch nicht berücksichtigt. Ein Vergleich mit Cloudkosten ist nur sinnvoll, wenn Qualitätsanforderungen, Aufgabenzahl und Verfügbarkeit vergleichbar sind.

### Budgetkontrolle

Der Host sollte vor einem Modellaufruf prüfen, ob das verbleibende Budget für die geplante Aktion ausreicht. Nach der Antwort werden tatsächliche Nutzungsdaten erfasst, sofern der Provider sie bereitstellt. Bei unvollständiger Abrechnung sind Schätzwerte deutlich zu kennzeichnen. Setze separate Limits für Task, Benutzer und Zeitraum. Eine wichtige Kennzahl ist `Gesamtkosten / Anzahl akzeptierter Ergebnisse`. Wenn kein Ergebnis akzeptiert wurde, ist diese Kennzahl nicht definiert; melde stattdessen Gesamtkosten und null Erfolge.

**Planung:** Erstelle drei Szenarien mit niedriger, mittlerer und hoher Nachfrage. Variiere durchschnittliche Modellaufrufe pro Task, Input- und Output-Tokens, Fallback-Rate und menschliche Prüfzeit. Verwende für reale Entscheidungen aktuelle Anbieterpreise und tatsächliche Messwerte. Beispielpreise in diesem Handbuch sind ausschließlich hypothetische Rechengrößen.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Eigene Hardware oder nutzungsbasierter Dienst?** Schätze die Nachfrage nicht nur in Nutzern, sondern in Aufgaben, Tokens und zeitlicher Parallelität. Ein kaum ausgelasteter eigener Server trägt seine Fixkosten trotzdem; bei hoher, gleichmäßiger Auslastung können diese pro Aufgabe sinken. Gehostete Dienste erleichtern Kapazitätsschwankungen, besitzen aber Preise, Quoten und Datenrestriktionen. Vergleiche beide Varianten anhand identischer Qualitäts- und Latenzziele. Berücksichtige neben Strom und Hardware auch Updates, Monitoring, Ausfälle und menschliche Wartung. Bei einem Agentensystem sind Fehlversuche und Korrekturschleifen Teil der Kosten. Berechne mehrere Nachfrage-Szenarien mit nachvollziehbaren Annahmen. Eine Kostenentscheidung sollte erst nach einer kleinen realen Messreihe getroffen werden; theoretische Tokenpreise oder maximale Hardwareleistung allein reichen dafür nicht aus.

## Verständnisfrage mit Musterlösung

Zwei Läufe kosten 0,10 und 0,30 €, nur der zweite ist erfolgreich. Lösung: Gesamtkosten pro akzeptiertem Ergebnis 0,40 €.

## Vertiefungsaufgabe

Berechne Kosten pro erfolgreicher Aufgabe statt pro Request und berücksichtige Wiederholungen sowie Hardwarebetrieb.

[Kapitelübersicht und Quellen](README.md)
