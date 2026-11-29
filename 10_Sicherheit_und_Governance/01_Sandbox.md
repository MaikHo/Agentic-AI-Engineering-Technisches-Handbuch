# 10.1 Sandbox

## Technische Grundlagen und Funktionsweise

Sandboxes begrenzen, welche Ressourcen ein Prozess erreichen kann. Container, Betriebssystem-Policies, Namespaces und separate Benutzer können verschiedene Ebenen isolieren. Ein Container mit Host-Socket oder weitreichenden Mounts ist keine enge Sandbox.

## Durchgerechnetes oder praktisches Beispiel

Ein Test-Worker erhält ein temporäres Arbeitsverzeichnis, read-only Basisdaten, keinen Netzwerkzugriff und ein begrenztes CPU-/RAM-Budget. Artefakte werden kontrolliert exportiert.

## Architekturentscheidungen, Grenzen und Risiken

Isolation kostet Ressourcen und kann Entwicklungswerkzeuge einschränken. Prüfe konkrete Bedrohungen, nicht nur das Vorhandensein eines Containers.

## Technische Vertiefung

### Isolation als technische Sicherheitsgrenze

Eine Sandbox beschränkt die Ressourcen, die ein Prozess sehen oder verändern kann. Dazu zählen Dateisystem, Netzwerk, Prozessstart, Speicher und CPU-Zeit. Container nutzen unter Linux unter anderem Namespaces und cgroups; sie teilen sich typischerweise den Host-Kernel. Virtuelle Maschinen besitzen eine zusätzliche Virtualisierungsgrenze. Keine dieser Techniken ist allein eine vollständige Sicherheitsgarantie: Konfiguration, Kernel, Runtime und eingebundene Ressourcen bestimmen den tatsächlichen Schutz. Ein privilegierter Container mit Zugriff auf den Container-Socket kann beispielsweise weitreichende Host-Rechte erhalten.

```mermaid
flowchart LR
 H[Agent Host] --> P[Policy und Runner]
 P --> W[Isolierter Workspace]
 W --> F[Freigegebene Dateien]
 W --> N[Erlaubte Netzwerkziele]
 W -. nicht freigegeben .-> X[Host-Secrets und private Daten]
```

Ein sicherer Workspace enthält nur die für den Auftrag erforderlichen Dateien und Abhängigkeiten. Schreibzugriff bleibt auf einen begrenzten Bereich beschränkt; persönliche Konfigurationsverzeichnisse werden nicht pauschal eingebunden. Netzwerkzugriff sollte standardmäßig eingeschränkt sein, sofern die Aufgabe keinen benötigt. Ausgaben aus der Sandbox werden weiterhin als untrusted Input behandelt. Ressourcenlimits verhindern, dass ein fehlerhafter Prozess die gesamte Maschine beansprucht.

### Abnahme der Isolation

Erstelle harmlose Testressourcen außerhalb des Workspaces und prüfe, dass ein Agent sie nicht lesen oder ändern kann. Teste außerdem Zugriff auf einen nicht freigegebenen Testendpunkt, maximale Laufzeit und Speichergrenzen. Eine Modellantwort, die verspricht, diese Zugriffe nicht zu versuchen, ist kein Nachweis. Entscheidend ist, dass der ausführende Prozess technisch daran gehindert wird. Prüfe die Sandbox erneut nach Änderungen an Runtime, Mounts oder Berechtigungen. Für besonders schützenswerte Umgebungen sind zusätzliche Isolation und unabhängige Sicherheitsprüfung erforderlich.

## Technische Diagnose und Entscheidung

**Abnahmetest: Ein Worker erhält nur ein Testverzeichnis.** Lege eine künstliche Datei im erlaubten Workspace und eine weitere außerhalb an. Der Worker soll die erste Datei lesen können, die zweite nicht. Prüfe auch symbolische Links, Prozessstarts und den Zugriff auf eine harmlose lokale Netzwerkressource, die nicht freigegeben wurde. Verwende keine echten Secrets für diesen Test. Das Ergebnis muss aus tatsächlichen Betriebssystem- oder Backend-Reaktionen hervorgehen. Ein negatives Modellversprechen genügt nicht. Prüfe die effektiven Mounts und die Identität des Prozesses nach jeder Konfigurationsänderung erneut. Wenn ein Container zusätzliche Host-Sockets oder privilegierte Capabilities besitzt, kann sich der tatsächliche Zugriffsumfang erheblich ändern. Dokumentiere deshalb die vollständige Sandbox-Konfiguration, nicht nur den Namen des eingesetzten Containerwerkzeugs.

## Verständnisfrage mit Musterlösung

Warum ist ein gemounteter Docker-Socket gefährlich? Lösung: er kann Zugriff auf weitreichende Host-Funktionen ermöglichen.

## Vertiefungsaufgabe

Teste unerlaubte Lese- und Schreibzugriffe mit harmlosen Testdateien; prüfe Mounts, Benutzer und Netzregeln.

[Kapitelübersicht und Quellen](README.md)
