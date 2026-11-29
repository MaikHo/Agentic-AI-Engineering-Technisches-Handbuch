# 3.4 Context Compaction

## Technische Grundlagen und Funktionsweise

Compaction ersetzt Teile des bisherigen Gesprächskontexts durch eine Zusammenfassung oder strukturierte Fakten. Sie ist verlustbehaftet und unterscheidet sich von KV-Caching: Letzteres optimiert Berechnung, ersteres verändert den Inhalt. Persistente Fakten und offene Aufgaben sollten nicht allein aus freier Zusammenfassung rekonstruiert werden.

## Durchgerechnetes oder praktisches Beispiel

Speichere Ziel, Entscheidungen, Dateipfade, Teststatus und offene Fragen als strukturierte Zustandsdaten. Nach Komprimierung lade bei Bedarf Originalnachrichten anhand stabiler IDs nach.

## Architekturentscheidungen, Grenzen und Risiken

Aggressive Komprimierung spart Tokens, verliert aber Nuancen, Widersprüche und zeitliche Reihenfolge.

## Technische Vertiefung

### Komprimierung ist verlustbehaftet

Context Compaction bezeichnet Verfahren, bei denen ältere Teile eines Gesprächs oder einer Agentenaktivität durch kürzere Repräsentationen ersetzt werden. Ein Host kann beispielsweise Tool-Ausgaben entfernen, wenn deren Artefakte extern gespeichert sind, oder einen längeren Dialog zusammenfassen. Eine modellbasierte Zusammenfassung ist jedoch selbst eine generative Ausgabe und kann wichtige Details auslassen, falsche Schlüsse übernehmen oder eine vorläufige Hypothese als bestätigte Entscheidung darstellen. Komprimierung muss deshalb von der Speicherung verbindlicher Arbeitsdaten unterschieden werden.

Ein sichererer Ansatz hält überprüfbare Fakten in einem strukturierten Zustand: Task-ID, Ziel, Akzeptanzkriterien, bereits entschiedene Randbedingungen, offene Fragen, Dateireferenzen, Teststatus und nächste erlaubte Aktion. Eine Zusammenfassung dient nur der Orientierung. Bei Bedarf kann der Agent den ursprünglichen Beleg erneut laden. Eine Versionsnummer oder ein Hash hilft zu erkennen, ob sich ein referenziertes Artefakt nach der Zusammenfassung geändert hat.

### Ablauf vor Erreichen des Limits

Der Host überwacht Tokenverbrauch und löst Compaction vor einer harten Grenze aus. Er bewahrt übergeordnete Regeln und die aktuelle Aufgabe unverändert. Tool-Ausgaben können durch eine Referenz plus Status ersetzt werden. Eine neue Zusammenfassung wird mit dem strukturierten Zustand abgeglichen. Erst nach erfolgreicher Speicherung beginnt der nächste Modellaufruf. Scheitert die Zusammenfassung, darf der persistente Zustand nicht überschrieben werden. Die Alternative ist ein bewusst neuer Dialog mit einem kompakten, überprüften Übergabepaket.

**Test:** Lege zu Beginn eines langen Testdialogs drei unveränderliche Anforderungen und zwei noch unbestätigte Annahmen fest. Erzwinge eine Komprimierung. Prüfe danach, ob Anforderungen, Annahmen und Quellen unterscheidbar geblieben sind. Wiederhole den Test mehrfach, um stochastische Fehler zu erfassen. Wenn eine Anforderung verloren geht, verbessere den Zustandsvertrag statt lediglich die Zusammenfassung zu verlängern.

## Technische Diagnose und Entscheidung

**Diagnose: Nach mehrfacher Komprimierung entstehen falsche Zusammenfassungen.** Speichere nicht nur die jeweils letzte Zusammenfassung, sondern Belegreferenzen und unveränderliche Entscheidungen. Eine Kette von Zusammenfassungen früherer Zusammenfassungen kann Details schrittweise verlieren. Erzeuge bei Bedarf eine neue Zusammenfassung aus den maßgeblichen Artefakten statt aus einer bereits verkürzten Darstellung. Für abgeschlossene Tool-Aufrufe ist der tatsächliche Status wichtiger als eine freie Beschreibung. Eine offene Frage bleibt offen, bis eine autorisierte Antwort vorliegt. Vergleiche vor und nach einer Komprimierung insbesondere negative Anforderungen wie „nicht verändern“ und Aussagen mit Unsicherheit. Führe einen erneuten Start aus dem gespeicherten Task-Zustand durch. Wenn dabei Ergebnisse fehlen, ist der Persistenzvertrag unzureichend und nicht lediglich die Modellzusammenfassung zu kurz.

## Verständnisfrage mit Musterlösung

Eine Zusammenfassung sagt 'Tests erfolgreich', der Originaltrace zeigt Fehler. Lösung: Originalnachweis priorisieren und Zusammenfassung korrigieren.

## Vertiefungsaufgabe

Speichere Task-ID, offene Fragen, Commit-ID und Pfade zu Testlogs separat; rekonstruiere die nächste Sitzung daraus.

[Kapitelübersicht und Quellen](README.md)
