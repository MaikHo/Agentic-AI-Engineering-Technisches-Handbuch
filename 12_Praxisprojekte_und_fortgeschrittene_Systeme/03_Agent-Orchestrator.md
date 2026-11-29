# 12.3 Agent-Orchestrator

## Technische Grundlagen und Funktionsweise

Ein Agent-Orchestrator koordiniert Aufgaben, Worker, Budgets und persistente Übergänge. Scheduling und Zustandsverwaltung sollten deterministisch sein, auch wenn einzelne Worker modellgestützt entscheiden. Leases und Heartbeats helfen bei Worker-Ausfällen.

## Durchgerechnetes oder praktisches Beispiel

Ein Task-Store enthält `Pending`, `Running`, `AwaitingApproval`, `Succeeded`, `Failed`. Ein Worker reserviert einen Task atomar und aktualisiert seinen Lease. Bei Ablauf prüft der Scheduler den letzten Checkpoint.

## Architekturentscheidungen, Grenzen und Risiken

Verteilte Worker erhöhen Durchsatz, benötigen aber Konfliktlösung, Idempotenz und konsistente Zustandsübergänge.

## Technische Vertiefung

### Projektentwurf: robuste Worker-Koordination

Ein Orchestrator besitzt einen Task-Store, Scheduler, Worker-Pool, Artefaktspeicher und eine Beobachtungsschicht. Der Scheduler wählt ausführbare Aufgaben anhand von Abhängigkeiten und verfügbaren Ressourcen. Ein Worker reserviert einen Task für eine begrenzte Zeit, verarbeitet ihn und aktualisiert den Status. Modellgestützte Worker können während der Ausführung dynamisch entscheiden, aber der Scheduler bestimmt, welche Tasks wann starten und welche Zustandsübergänge zulässig sind.

```mermaid
sequenceDiagram
 participant S as Scheduler
 participant D as Task Store
 participant W as Worker
 S->>D: Ausführbare Tasks suchen
 W->>D: Task atomar reservieren
 D-->>W: Lease und Versionsnummer
 W->>D: Heartbeat und Fortschritt
 W->>D: Ergebnis und Status atomar speichern
 S->>D: Abhängige Tasks freigeben
```

### Lease und konkurrierende Worker

Ein Lease verhindert nicht automatisch, dass ein alter Worker nach Ablauf weiterläuft. Ein Fencing Token oder eine Versionsprüfung ermöglicht dem Store, veraltete Schreibversuche zurückzuweisen. Bei externen Aktionen muss zusätzlich Idempotenz oder eine geeignete externe Sperre vorhanden sein. Der Scheduler begrenzt parallele Modellrequests, um Ressourcenerschöpfung zu vermeiden. Prioritäten sollten so gestaltet sein, dass niedrig priorisierte Aufgaben nicht dauerhaft verhungern.

Beginne mit einer relationalen Datenbank und einem Workerprozess. Ergänze verteilte Worker erst, wenn Durchsatz oder Isolation dies erfordern. Eine komplexe Nachrichtenplattform ist für einen kleinen lokalen Scheduler nicht zwingend notwendig. Teste konkurrierende Reservierung, Worker-Absturz, Lease-Ablauf, abhängige Tasks und erneute Ausführung nach Neustart. Der Test muss nicht nur erfolgreiche Läufe, sondern auch doppelte Effekte und verlorene Zustandsübergänge erkennen.

## Technische Diagnose und Entscheidung

**Abnahmeprojekt: Ein Scheduler mit zwei konkurrierenden Workern.** Erzeuge eine kleine Taskmenge mit unabhängigen Aufgaben und mindestens einer Abhängigkeit. Beide Worker versuchen gleichzeitig, denselben ausführbaren Task zu reservieren. Nur einer darf die gültige Reservierung erhalten. Beende diesen Worker kontrolliert, sodass sein Lease ausläuft. Der Scheduler soll einen zulässigen Wiederaufnahmezustand herstellen, ohne veraltete Schreibversuche des ersten Workers zu akzeptieren. Simuliere danach einen externen Seiteneffekt mit einer stabilen Operations-ID. Eine Wiederholung darf das Ergebnis nicht duplizieren. Prüfe, dass abhängige Tasks erst nach einem akzeptierten Vorgängerergebnis starten. Erfasse Status, Zeit und Anzahl der Versuche in strukturierten Daten. Ein solcher Test liefert mehr Erkenntnisse über die Orchestratorarchitektur als ein ausschließlich erfolgreicher Demo-Lauf mit einem einzigen Worker.

## Verständnisfrage mit Musterlösung

Zwei Worker reservieren denselben Task. Lösung: atomare Compare-and-Swap-Operation oder transaktionale Sperre.

## Vertiefungsaufgabe

MVP: zwei abhängige Tasks, ein Fake-Modelclient und Neustart aus einem Checkpoint. Abnahme: kein doppelter externer Effekt.

[Kapitelübersicht und Quellen](README.md)
