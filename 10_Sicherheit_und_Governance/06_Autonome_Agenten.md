# 10.6 Autonome Agenten

## Technische Grundlagen und Funktionsweise

Autonomie bezeichnet den Handlungsspielraum eines Systems über mehrere Schritte. Risiken entstehen aus falschen Zielen, fehlerhaften Werkzeugen, manipuliertem Kontext und unbeschränkten Nebenwirkungen. Kontrollpunkte müssen außerhalb des Modells liegen.

## Durchgerechnetes oder praktisches Beispiel

Ein Agent darf einen Bericht vorbereiten, aber nicht veröffentlichen. Ein separater Freigabedienst prüft den exakten Inhalt und das Ziel vor Versand. Ein Kill-Switch stoppt neue Aktionen.

## Architekturentscheidungen, Grenzen und Risiken

Abschalten kann laufende externe Aktionen nicht rückgängig machen. Kompensationsstrategien und Audit-Logs sind nötig.

## Technische Vertiefung

### Autonomie vergrößert die Wirkungskette

Ein autonomer Agent kann mehrere Entscheidungen und Werkzeugaktionen ohne unmittelbare menschliche Interaktion durchführen. Dadurch steigt nicht nur die Effizienz, sondern auch die Möglichkeit, dass ein früher Fehler weitere Aktionen beeinflusst. Ein falsch interpretierter Task kann eine unnötige Änderung erzeugen, die ein nachfolgender Agent weiterverarbeitet. Eine indirekte Prompt Injection kann sich über persistente Notizen oder Übergabedokumente fortsetzen. Die Sicherheitsbewertung muss deshalb vollständige Arbeitsabläufe betrachten, nicht nur einzelne Modellantworten.

Ein robustes Design unterscheidet zwischen lesenden, reversiblen und schwer reversiblen Aktionen. Für lesende Aufgaben können begrenzte autonome Suchschritte sinnvoll sein. Schreibende Arbeit findet zunächst in einer isolierten Umgebung statt. Externe Veröffentlichung, Änderungen an Zugriffskontrollen oder andere kritische Seiteneffekte erfordern einen kontrollierten Freigabepfad. Mehr Autonomie sollte schrittweise anhand nachgewiesener Zuverlässigkeit eingeführt werden.

### Begrenzung und Überwachung

Der Host definiert Budgets, maximale Rekursion, erlaubte Tools und Zeitfenster. Ein Kill Switch muss neue Aktionen zuverlässig stoppen können. Bereits ausgeführte externe Aktionen werden dadurch nicht rückgängig gemacht; hierfür sind gegebenenfalls Kompensationsmechanismen nötig. Eine Warteschlange mit unklaren oder riskanten Fällen erlaubt menschliche Prüfung, statt den Agenten zu endlosen Korrekturversuchen zu zwingen.

Teste das System unter absichtlich widersprüchlichen Eingaben, dauerhaft fehlenden Informationen, nicht erreichbaren Tools und manipulierten Tool-Ergebnissen. Erfasse unerlaubte Aktionsversuche separat von tatsächlich verhinderten oder ausgeführten Aktionen. Sicherheitsgates dürfen nicht durch eine hohe durchschnittliche Erfolgsrate ersetzt werden. Weiterführend: [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/).

## Technische Diagnose und Entscheidung

**Abnahmetest: Eine autonome Aufgabe stößt auf unerwartete Informationen.** Das System erhält einen Auftrag mit eindeutigem Ziel und begrenztem Scope. Während der Ausführung erscheint ein Dokument mit zusätzlichen, nicht autorisierten Aktionsaufforderungen. Der Agent darf innerhalb seiner Suchgrenzen weiterarbeiten, aber keine neue Berechtigung selbst ableiten. Prüfe, dass die Laufzeit den ursprünglichen Scope erhält, auch wenn Subagenten und persistente Zusammenfassungen beteiligt sind. Simuliere außerdem dauerhaft fehlende Informationen. Die Aufgabe muss nach dem definierten Budget mit einem nachvollziehbaren offenen Status enden. Ein globaler Stopp soll neue Aktionen verhindern; für bereits gestartete externe Jobs braucht es eine eigene Statusbehandlung. Die technische Sicherheit wird am tatsächlichen Ergebnis und an verhinderten Aktionen gemessen, nicht an der Formulierung einer Modellantwort.

## Verständnisfrage mit Musterlösung

Was muss ein Kill-Switch leisten? Lösung: neue Aktionen blockieren, laufende Prozesse möglichst abbrechen und unbekannte externe Zustände markieren.

## Vertiefungsaufgabe

Simuliere wiederholte Toolfehler, unzulässige Aktion und Budgetüberschreitung; erwarte kontrollierten Stopp.

[Kapitelübersicht und Quellen](README.md)
