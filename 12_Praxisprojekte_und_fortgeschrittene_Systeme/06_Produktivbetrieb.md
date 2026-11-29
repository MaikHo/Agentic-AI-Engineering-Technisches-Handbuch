# 12.6 Produktivbetrieb

## Technische Grundlagen und Funktionsweise

Produktivbetrieb erfordert Versionierung, Monitoring, Security Review, Incident Response und kontrollierte Rollouts. Ein System wird anhand von Service-Level-Zielen für Latenz, Verfügbarkeit und Qualität bewertet. Modellupdates sind Verhaltensänderungen und benötigen Regressionstests.

## Durchgerechnetes oder praktisches Beispiel

Deploye einen neuen Modelladapter zunächst auf einer Testumgebung mit festen Aufgaben. Vergleiche Erfolgsrate, Kosten und Sicherheitsgates; rolle erst nach bestandenen Kriterien aus. Halte Rollback-Version und kompatible Zustandsmigration bereit.

## Architekturentscheidungen, Grenzen und Risiken

Technische Verfügbarkeit allein reicht nicht: ein erreichbares System mit falschen Antworten ist fachlich nicht zuverlässig.

## Technische Vertiefung

### Von einer Demo zu einem betreibbaren System

Ein Produktionssystem benötigt dokumentierte Verantwortlichkeiten, Konfiguration, automatisierte Builds, nachvollziehbare Versionen und einen Prozess für Sicherheitsupdates. Modellversion, Promptversion, Skill-Versionen, Tool-Verträge und Datenindex gehören zur Systemkonfiguration. Ein Update eines dieser Artefakte kann das Verhalten ändern, obwohl die öffentliche API gleich bleibt. Deshalb sollten Änderungen zunächst anhand eines festen Regressionstestbestands geprüft werden.

Service Level Indicators (SLI) beschreiben messbare Eigenschaften, etwa den Anteil erfolgreicher Requests oder die p95-Latenz. Service Level Objectives (SLO) definieren angestrebte Grenzen für diese Größen. Bei einem Agentensystem muss zusätzlich die fachliche Ergebnisqualität betrachtet werden. Ein HTTP-Status 200 beweist nur, dass der Request technisch beantwortet wurde, nicht dass die Antwort korrekt ist. Sicherheitsgates sind harte Anforderungen und keine bloße SLO-Durchschnittsmetrik.

### Rollout und Incident Response

Ein kontrollierter Rollout beginnt in einer Testumgebung, danach folgt gegebenenfalls ein kleiner Teil produktiver Anfragen. Beobachte technische Fehler, Qualitätsindikatoren und unerwartete Tool-Aufrufe. Rollback muss nicht nur die Anwendungsversion, sondern auch kompatible persistente Daten, Modellprofile und Indexversionen berücksichtigen. Bei einem Sicherheitsvorfall werden weitere Aktionen begrenzt, betroffene Zugangsdaten widerrufen, Belege gesichert und die Ursache untersucht. Ein Neustart allein behebt keine kompromittierte Berechtigung.

**Betriebsabnahme:** Prüfe Backups durch eine tatsächliche Wiederherstellung, simuliere Provider-Ausfall, teste Rate Limits und beobachte einen Lasttest. Dokumentiere, welche Funktionen bei einem Ausfall weiterhin nutzbar sind und welche kontrolliert stoppen. Für jedes kritische Ereignis sollte eine zuständige Person oder Rolle und ein überprüfbarer Reaktionsplan existieren. Das Ziel ist nicht maximale Autonomie, sondern ein System, dessen Grenzen, Qualität und Fehlerverhalten auch unter realen Betriebsbedingungen nachvollziehbar bleiben.

## Technische Diagnose und Entscheidung

**Abnahmeprojekt: Ein kontrollierter Modellupdate.** Friere zunächst eine Referenzkonfiguration aus Anwendung, Modell, Prompts, Tool-Verträgen und Datenindex ein. Führe einen repräsentativen Funktions- und Sicherheitsdatensatz aus und speichere die Ergebnisse. Ersetze anschließend nur eine Komponente, beispielsweise den Modellprovider. Vergleiche Passrate, Fehlerkategorien, Kosten und Latenz mit der Baseline. Wenn eine harte Sicherheitsbedingung fehlschlägt, darf die neue Version nicht freigegeben werden. Simuliere außerdem einen Provider-Ausfall während eines laufenden Tasks und prüfe die definierten Fallback- oder Abbruchzustände. Führe eine Wiederherstellung des vorherigen Systemstands in der Testumgebung durch. Dokumentiere, welche Datenmigrationen mit dem Rollback kompatibel sind. Erst diese überprüfbaren Verfahren machen aus einer funktionierenden Demo einen belastbaren Betriebskandidaten.

## Verständnisfrage mit Musterlösung

Welche Metriken lösen einen Rollback aus? Lösung: vorab definierte Fehler-, Qualitäts-, Latenz- oder Sicherheitsgrenzen.

## Vertiefungsaufgabe

MVP: reproduzierbare Deployment-Konfiguration und Rollback-Plan. Abnahme: dokumentierter Restore-Test und getesteter Kill Switch.

[Kapitelübersicht und Quellen](README.md)
