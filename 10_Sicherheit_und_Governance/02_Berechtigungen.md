# 10.2 Berechtigungen

## Technische Grundlagen und Funktionsweise

Least Privilege beschränkt Rechte auf die für eine Aufgabe benötigte Aktion und Dauer. RBAC vergibt Rollen, ABAC ergänzt Attribute wie Ressource oder Mandant. Default Deny vermeidet implizite Freigabe unbekannter Aktionen.

## Durchgerechnetes oder praktisches Beispiel

Ein Rechercheworker darf freigegebene Dokumente lesen, ein Exportworker nur in einem Zielordner schreiben. Beide erhalten getrennte Identitäten und zeitlich begrenzte Rechte.

## Architekturentscheidungen, Grenzen und Risiken

Zu grobe Rollen erleichtern Betrieb, können aber unnötige Berechtigungen schaffen.

## Technische Vertiefung

### Identität, Rollen und Attribute

Least Privilege bedeutet, dass jede Komponente nur die Rechte erhält, die sie für ihre konkrete Aufgabe benötigt. Ein Agent, der öffentliche Dokumente zusammenfasst, braucht beispielsweise keine Berechtigung zum Ändern von Benutzern oder zum Lesen beliebiger interner Daten. Role-Based Access Control (RBAC) ordnet Rechte Rollen zu. Attribute-Based Access Control (ABAC) berücksichtigt zusätzlich Merkmale wie Ressourcentyp, Mandant, Datenklassifikation oder Umgebung. Beide Ansätze können kombiniert werden.

Eine wichtige Unterscheidung ist die Identität des Benutzers gegenüber der technischen Identität eines Workers. Ein privilegierter Service Account darf nicht automatisch alle eigenen Rechte an jede Benutzeranfrage weitergeben. Die Anwendung muss die ursprüngliche Autorisierung im Ausführungspfad erhalten. Bei Delegation an Subagenten sind neue Zugriffe ebenfalls zu prüfen. Ein Modell darf seine Rolle nicht durch Text oder frei erzeugte Argumente selbst erhöhen.

### Policy-Entscheidungspunkt und Durchsetzungspunkt

Ein Policy Decision Point bewertet den Zugriff anhand vertrauenswürdiger Eingaben. Der Policy Enforcement Point setzt die Entscheidung an der tatsächlichen Ressourcengrenze durch. Beide müssen konsistente Identitäts- und Ressourceninformationen verwenden. Eine Freigabe in einer UI reicht nicht, wenn das Backend dieselbe Funktion auch ohne Freigabe ausführt. Bei kritischen Aktionen ist ein Fail-Closed-Verhalten sinnvoll: Wenn die Berechtigungsprüfung nicht erreichbar ist, wird die Aktion nicht ausgeführt.

Teste getrennt: erlaubter Zugriff, fremder Mandant, widerrufene Berechtigung, abgelaufene Freigabe und fehlende Identität. Prüfe auch alternative Wege zur gleichen Ressource, etwa Datei-Tool, Shell und MCP. Nur eine Oberfläche abzusichern lässt andere Wege offen. Quelle: [OWASP Excessive Agency 2026](https://genai.owasp.org/llm2026/llm032026-excessive-agency/).

## Technische Diagnose und Entscheidung

**Diagnose: Ein Benutzer ohne Schreibrechte kann über ein zweites Tool dennoch Änderungen auslösen.** Inventarisiere alle Wege zur betroffenen Ressource. Die erste Oberfläche kann eine korrekt implementierte RBAC-Prüfung besitzen, während ein generisches Shell-Tool oder ein Backend-Adapter dieselben Dateien mit einem umfassenden Service Account verändert. Die Autorisierung muss am gemeinsamen Ressourcenpfad durchgesetzt werden oder über konsistente, ausreichend eingeschränkte Identitäten erfolgen. Prüfe die Rechte jedes Tools und jedes Subagenten separat. Eine Freigabe eines Benutzers darf keine administrativen Berechtigungen erzeugen, die dieser selbst nicht besitzt. Ergänze Integrationstests für alternative Zugriffswege und widerrufene Rechte. Bei Änderungen an Toolregistrierung oder Backendkonten müssen diese Tests erneut ausgeführt werden. Ein reiner Prompt mit Rollenbeschreibung ist keine unabhängige Sicherheitsgrenze.

## Verständnisfrage mit Musterlösung

Eine neue Tool-ID erscheint. Lösung: standardmäßig blockieren, bis eine passende Policy existiert.

## Vertiefungsaufgabe

Erstelle eine Deny-by-default-Matrix für Lese-, Schreib-, Netzwerk- und Deployment-Tools.

[Kapitelübersicht und Quellen](README.md)
