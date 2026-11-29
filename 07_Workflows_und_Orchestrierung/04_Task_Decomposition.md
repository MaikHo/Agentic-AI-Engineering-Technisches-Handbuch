# 7.4 Task Decomposition

## Technische Grundlagen und Funktionsweise

Task Decomposition teilt Ziele in überprüfbare Arbeitspakete mit Abhängigkeiten. Ein Task sollte eine klare Änderung, Eingaben und ein Abnahmekriterium besitzen. Ein DAG repräsentiert Abhängigkeiten; unabhängige Knoten können parallel geplant werden.

## Durchgerechnetes oder praktisches Beispiel

A definiert API-Vertrag, B implementiert Server, C implementiert Client, D integriert beide. B und C hängen von A ab; D wartet auf B und C.

## Architekturentscheidungen, Grenzen und Risiken

Zu kleine Tasks erzeugen Verwaltungsaufwand, zu große erschweren Fehlerlokalisierung. Gemeinsame Dateien können trotz logischer Unabhängigkeit Konflikte erzeugen.

## Technische Vertiefung

### Zerlegung nach überprüfbaren Ergebnissen

Task Decomposition teilt ein Ziel in kleine Arbeitseinheiten mit definiertem Ergebnis. Eine sinnvolle Aufgabe ist nicht bloß eine Aktion wie „Datei öffnen“, sondern erzeugt einen nachvollziehbaren Fortschritt. Ein Task zur API-Änderung könnte eine neue Validierungsregel, einen passenden Regressionstest und die aktualisierte Dokumentation als Akzeptanzkriterien enthalten. Die Ausführungsdetails bleiben innerhalb dieses Rahmens flexibel. Zu große Tasks erschweren Fehlerdiagnose und Wiederaufnahme; zu kleine Tasks erzeugen unnötig viele Übergaben und Zustandsänderungen.

Abhängigkeiten werden explizit modelliert. Ein Task zum Testen eines neuen Endpunkts benötigt dessen Vertrag oder Implementierung. Zwei unabhängige Dokumentationsaufgaben können parallel bearbeitet werden. Zyklen im Abhängigkeitsgraph müssen erkannt werden, bevor der Scheduler dauerhaft auf nicht erfüllbare Bedingungen wartet. Technische Abhängigkeiten und organisatorische Freigaben sollten getrennt erfasst werden.

### Beispiel einer Task-Definition

```json
{
  "id": "T-104",
  "objective": "Leere Eingaben im Parser ablehnen",
  "dependsOn": ["T-103"],
  "scope": ["src/Parser.cs", "tests/ParserTests.cs"],
  "acceptance": ["Leere Eingabe liefert definierten Fehler", "Bestehende Tests bestehen"]
}
```

Diese Definition legt keinen konkreten Algorithmus fest, aber Scope und Erfolg sind kontrollierbar. Ein Planner kann einen solchen Vorschlag erzeugen; der Scheduler validiert IDs, Abhängigkeiten und zulässige Bereiche. Eine Änderung des Ziels ist eine neue Entscheidung, keine automatisch erlaubte Anpassung durch den Worker. Prüfe bei der Taskplanung, ob jede Aufgabe ein eindeutiges Artefakt erzeugt, ob alle Voraussetzungen vorhanden sind und ob der Umfang durch eine einzelne überprüfbare Arbeitseinheit abgedeckt werden kann.

## Technische Diagnose und Entscheidung

**Diagnose: Ein Plan enthält sehr viele kleine Tasks, aber wenig nachvollziehbaren Fortschritt.** Kontrolliere, ob jeder Task einen überprüfbaren Beitrag zum Ziel liefert. Reine Zwischenschritte wie „Datei öffnen“ oder „Prompt lesen“ gehören normalerweise in die Ausführung eines Tasks, nicht in den persistenten Projektplan. Zu große Einheiten sollten dagegen in fachlich zusammenhängende Ergebnisse aufgeteilt werden. Wenn sich Abhängigkeiten während der Arbeit ändern, muss der Plan aktualisiert und auf Zyklen geprüft werden. Offene Anforderungen dürfen nicht in scheinbar erledigte Tasks umgewandelt werden. Ein Planner kann Alternativen vorschlagen, die endgültige Gültigkeit ergibt sich aus der bestätigten Spezifikation. Prüfe bei der Abnahme auch, dass unvollständige Arbeit nicht als abgeschlossene Teilaufgabe dargestellt wird, nur weil ein Zwischenschritt ausgeführt wurde.

## Verständnisfrage mit Musterlösung

Welche Tasks können parallel laufen? Lösung: B und C nach Abschluss von A, sofern Schreibbereiche getrennt sind.

## Vertiefungsaufgabe

Erstelle einen gerichteten azyklischen Graphen für Datenmodell, Repository, API und Tests; überprüfe Abhängigkeiten.

[Kapitelübersicht und Quellen](README.md)
