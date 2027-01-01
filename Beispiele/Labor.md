# Praktische Laborversuche

## Modellverhalten und Speicher (Kapitel 1 und 11)

`python3 Beispiele/grundlagen.py` führt vier Tests aus. Ändere danach die Temperatur im Test von 0,5 auf 2. Die Verteilung wird flacher. Die Implementierung subtrahiert das maximale Logit vor der Exponentialfunktion, wodurch große positive Werte nicht zum Überlauf führen. Das verändert die Verteilung mathematisch nicht, weil der gemeinsame Faktor im Nenner wegfällt. Die Cache-Funktion modelliert nur vollständige KV-Tensoren; reale Runtime-Messungen können abweichen.

## Retrieval (Kapitel 8)

Der RRF-Test fusioniert zwei Ranglisten. Ändere die Ranglisten und beobachte, wie wiederholte Treffer bevorzugt werden. RRF setzt keine vergleichbaren Rohscores voraus. Das Beispiel implementiert keine Vektordatenbank und keinen Reranker. Vergleiche es mit `retrieval.py`, das lexikalische Wortüberlappung demonstriert. `vector_search.py` ergänzt eine exakte Kosinus-Suche mit künstlichen Vektoren.

## Persistenz (Kapitel 7 und 12)

`python3 Beispiele/checkpoints.py` testet, dass eine Task nach erneuter Initialisierung des Stores weiterhin reserviert ist. Das UPDATE enthält die Zustandsbedingung in derselben SQL-Operation, statt zunächst den Status zu lesen und anschließend ungeschützt zu ändern. Der Test simuliert konkurrierende Eigentümer sequenziell; er ist kein Last- oder Parallelitätstest. Ein produktives System benötigt zusätzliche Lease-IDs, Heartbeats, Fehlerzustände, Audit und eine Wiederaufnahme-Policy. Ein abgelaufener Lease darf nicht automatisch eine bereits ausgeführte externe Aktion wiederholen.

### Absturz nach der Auftragsbestätigung

Starte `python3 Beispiele/wiederanlauf.py -v` (Python 3.9 oder neuer, nur Standardbibliothek). Der erste Worker bestellt ein Video beim simulierten Zieldienst und beendet sich mit Code 23, bevor er die Auftragsnummer im Task-Store speichern kann. Beide SQLite-Dateien bleiben für den zweiten Prozess erhalten. Beim Ablauf des Leases übernimmt er den Auftrag mit derselben Operations-ID. Erwartung: zwei Bestellversuche, **ein** Videoauftrag und dessen ursprüngliche Nummer im abgeschlossenen Task.

Der zweite Test verwendet eine logische Uhr. Bei Tick 9 ist die Übernahme gesperrt, bei Tick 10 ist sie erlaubt. Versuche als Gegenprobe, in `abschliessen` die Bedingung `generation=?` durch `generation>=?` zu ersetzen. Jetzt kann der alte Worker den neuen Lease zum Schreiben nutzen. Der Test muss fehlschlagen. Mache die Änderung danach rückgängig.

Die Generation schützt nur den Task-Store. Der simulierte Dienst erkennt denselben Auftrag an der stabilen Operations-ID und liefert den vorhandenen Beleg zurück. Prüfe bei einem realen Dienst, wie lange und für welche Nutzlast das gilt. Ist die Auftragsnummer bekannt, frage den Status ab. Fehlt sie und gibt es keinen verlässlichen Duplikatschutz, gleiche den Auftrag mit dem Dienst ab oder lasse ihn manuell klären, bevor erneut Kosten entstehen.

## Agentensteuerung (Kapitel 4 und 9)

Das C#-Beispiel im Ordner AgentLoop nutzt einen Fake, um den Ablauf ohne echten Modellserver nachzuvollziehen. Tausche die erste Entscheidung testweise gegen eine unbekannte Aktion aus. Erwartung: Denied, keine Toolausführung. Erweitere den Controller anschließend um ein dediziertes Budgetobjekt und eine Audit-Schnittstelle. Ein Test sollte nicht auf Textähnlichkeit prüfen, sondern auf Status, Aufrufanzahl und Seiteneffekte. Das Beispiel ist nicht als Produktionssandbox gedacht.

## Labor: Zugriffsschutz bei Retrieval (Kapitel 8 und 10)

Voraussetzung ist Python 3.9 oder neuer; externe Bibliotheken, Netzwerk oder Modellgewichte sind nicht erforderlich. Starte `python3 Beispiele/vector_search.py` vom Hauptverzeichnis aus. Das Programm enthält drei Tests für die Distanzfunktion, ungültige Vektoren und Zugriffsschutz. Die künstlichen Vektoren sind bewusst zweidimensional, damit das Ergebnis ohne Embedding-Modell nachvollzogen werden kann. Das Dokument `private` besitzt einen Vektor, der exakt mit dem Anfragevektor übereinstimmt. Dennoch darf Alice dieses Dokument nicht erhalten, weil nur Bob in der Berechtigungsliste steht. Für Alice wird deshalb `public` ausgewählt, obwohl sein Ähnlichkeitswert etwas niedriger ist. Für Bob ist `private` der erste Treffer.

Der relevante Ablauf ist Filterung, Berechnung der Ähnlichkeit und Ranking. Wird die Reihenfolge umgedreht und werden die ersten k globalen Treffer ermittelt, kann eine anschließende Filterung zwar den fremden Treffer entfernen, aber unter Umständen kein erlaubtes Ergebnis mehr liefern. Bei k=1 liefert diese fehlerhafte Variante Alice in der Beispielsammlung eine leere Liste, obwohl `public` ein zulässiger Treffer wäre. Ein noch schwerwiegenderer Fehler wäre es, die ungefilterte Liste zunächst an das Modell zu senden und erst dessen finale Antwort zu filtern. Das Modell hätte die fremden Daten bereits erhalten.

**Erweiterungsaufgabe:** Ergänze ein drittes Benutzerkonto und einen weiteren Eintrag, dessen Vektor mit der Anfrage übereinstimmt. Teste Gleichstände, fehlende Rechte und ungültige Vektoren. Führe anschließend eine lexikalische Suche mit `retrieval.py` durch und fusioniere die Ranglisten mit `rrf` aus `grundlagen.py`. Achte darauf, dass beide Kandidatenlisten bereits auf denselben berechtigten Benutzer beschränkt sind. Miss Precision@k und Recall@k anhand einer selbst definierten Menge relevanter erlaubter Dokumente.

**Grenzen:** Die Identität wird im Beispiel direkt als Testparameter übergeben. In einer realen Anwendung muss sie aus einer authentifizierten Sitzung oder einer geprüften Serviceidentität stammen. Die Suche ist linear in der Dokumentanzahl und verwendet weder HNSW noch einen produktiven Vektordatenbankserver. Die Berechtigungsliste im Arbeitsspeicher dient nur der Demonstration. Für produktive Systeme müssen Datenbankfilter, konkurrierende Rechteänderungen, Löschvorgänge, Indexmigrationen und die Autorisierung jeder nachgelagerten Quellabfrage geprüft werden.

## Labor: Konkrete Freigaben und veränderte Nutzlast (Kapitel 6, 7 und 10)

Führe `python3 Beispiele/approval.py` aus. Das Beispiel erzeugt einen unveränderlichen Aktionsvorschlag mit Task-ID, Aktionstyp, Zielressource und Nutzlast. Aus einer kanonisch serialisierten Repräsentation wird ein SHA-256-Hash berechnet. Eine Freigabe bezieht sich auf diesen Hash und besitzt eine Benutzeridentität und einen Ablaufzeitpunkt. Der Test überprüft, dass eine gültige Freigabe die unveränderte Aktion erlaubt, eine geänderte Nutzlast oder eine andere Task-ID jedoch nicht. Auch die aktuelle Ressourcenberechtigung muss weiterhin bestehen. Das verhindert, dass eine alte Zustimmung nach Entzug der Rechte automatisch gültig bleibt.

Ein Hash ist hier keine Signatur und kein Authentifizierungsnachweis. Er dient ausschließlich dazu, eine bereits vertrauenswürdig gespeicherte Freigabe eindeutig an einen Vorschlag zu binden. In einer realen Anwendung darf das Modell kein beliebiges Approval-Objekt erzeugen und als gültigen Nachweis einreichen. Der Host muss die Freigabe serverseitig speichern und ihre Herkunft prüfen. Die Uhrzeit stammt ebenfalls aus einer vertrauenswürdigen Laufzeitquelle. Die Prüfung muss möglichst nahe an der tatsächlichen Aktion stattfinden, damit eine Änderung zwischen Prüfung und Ausführung nicht unbemerkt bleibt.

**Erweiterungsaufgabe:** Ergänze eine eindeutige Freigabe-ID und einen Status für bereits verwendete Genehmigungen. Definiere, ob ein zweiter Aufruf mit identischer Freigabe erlaubt ist. Für nicht idempotente Aktionen muss ein doppelter Seiteneffekt verhindert werden. Simuliere einen Absturz zwischen Freigabe und Ausführung sowie nach Ausführung, aber vor der Bestätigung. Verwende einen rein lokalen Dummy-Effekt, der sich zählen lässt. Die Musterlösung besteht darin, die Operations-ID dauerhaft zu speichern und den externen Ergebnisstatus vor einer möglichen Wiederholung abzugleichen. Bei einem unbekannten Zustand ist eine kontrollierte Klärung vorzuziehen.

**Grenzen:** Das Beispiel führt keinerlei Schreibzugriff aus und stellt keinen vollständigen Approval-Service bereit. Es demonstriert die Prüfbedingungen anhand deterministischer Testdaten. Für einen produktiven Service sind Authentifizierung, geschützte Persistenz, Replay-Schutz, Transaktionsgrenzen, Audit und gegebenenfalls eine erneute menschliche Freigabe erforderlich.
