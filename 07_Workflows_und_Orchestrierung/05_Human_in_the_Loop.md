# 7.5 Human in the Loop

## Technische Grundlagen und Funktionsweise

Human in the Loop bedeutet, dass menschliche Entscheidungen an definierten Kontrollpunkten eingeholt werden. Freigaben sollten den konkreten Plan, Risiken, Ressourcen und erwartete Nebenwirkung sichtbar machen. Ein wartender Auftrag muss persistent gespeichert werden.

## Durchgerechnetes oder praktisches Beispiel

Vor einem Versand zeigt der Host Empfänger, Inhalt und Anhänge. Die Freigabe bindet einen Hash der Aktion; jede Änderung des Inhalts invalidiert sie.

## Architekturentscheidungen, Grenzen und Risiken

Zu viele Freigaben führen zu Ermüdung. Risikobasierte Gates für irreversible oder externe Aktionen sind sinnvoller als Bestätigung jedes Lesezugriffs.

## Technische Vertiefung

### Menschliche Freigabe als Zustandsübergang

Human in the Loop bedeutet nicht, dass ein Benutzer jede Modellnachricht kontrollieren muss. Es bezeichnet bewusst platzierte menschliche Entscheidungen, insbesondere bei schwer reversiblen Aktionen, unklaren Anforderungen oder widersprüchlichen Ergebnissen. Ein Freigabedialog muss die tatsächliche Aktion erklären: Zielressource, Inhalt, erwartete Wirkung, Alternativen und mögliche Risiken. Eine allgemeine Frage wie „Darf ich weitermachen?“ ist für die Autorisierung einer konkreten externen Aktion unzureichend.

```mermaid
stateDiagram-v2
 Proposed --> AwaitingApproval
 AwaitingApproval --> Approved: konkreter Vorschlag bestätigt
 AwaitingApproval --> Rejected: abgelehnt
 AwaitingApproval --> Expired: Frist abgelaufen
 Approved --> Executing: unveränderter Vorschlag und Policy gültig
 Executing --> Verified
```

Der Host speichert die Entscheidung zusammen mit Benutzeridentität, Zeitpunkt und einem Hash des freigegebenen Vorschlags. Wird die Nutzlast zwischen Freigabe und Ausführung geändert, muss erneut geprüft werden. Eine Genehmigung darf nicht unbemerkt auf andere Tasks oder Empfänger übertragen werden. Wird ein Lauf wiederaufgenommen, sind zudem aktuelle Berechtigungen und der Ressourcenstatus zu prüfen.

### Trade-off

Zu viele Freigaben erzeugen Ermüdung: Benutzer bestätigen routinemäßig, ohne Details zu lesen. Zu wenige Freigaben vergrößern den möglichen Schaden. Gruppiere zusammenhängende, reversible Änderungen, ohne unterschiedliche Risiken zu verstecken. Lesende Zugriffe auf öffentliche Informationen benötigen andere Regeln als ein produktiver Schreibzugriff. Teste, dass Ablehnung, abgelaufene Freigabe und geänderte Nutzlast zu keiner Aktion führen. Eine Freigabe ist eine technische Information über Zustimmung, aber keine Aufhebung anderer Sicherheitsbedingungen.

## Technische Diagnose und Entscheidung

**Diagnose: Benutzer bestätigen wiederholt Freigaben, ohne den Inhalt zu prüfen.** Analysiere, welche Entscheidungen tatsächlich relevant sind. Eine Leseoperation auf einem bereits freigegebenen öffentlichen Bereich muss nicht dieselbe Aufmerksamkeit beanspruchen wie das Veröffentlichen einer Änderung. Gruppiere reversible Operationen innerhalb eines klaren Scopes und zeige bei kritischen Aktionen konkrete Auswirkungen. Eine Freigabe sollte verständliche Zielressourcen und eine Vorschau der Änderung enthalten. Bei einem mehrstufigen Vorgang muss erkennbar sein, ob nur der nächste Schritt oder eine ganze fest definierte Gruppe autorisiert wird. Widerrufene oder abgelaufene Entscheidungen sind vor Ausführung erneut zu prüfen. Miss die Anzahl erforderlicher Eingriffe und unerlaubter Versuche, um den Prozess zu verbessern. Reduziere Reibung nicht durch pauschale Freigabe sämtlicher Werkzeuge.

## Verständnisfrage mit Musterlösung

Nach Freigabe ändert sich der Empfänger. Lösung: neue Freigabe erforderlich.

## Vertiefungsaufgabe

Zeige vor einem Deployment Zielumgebung, Artefakt-Hash und geplante Änderung; speichere die Freigabe auditierbar.

[Kapitelübersicht und Quellen](README.md)
