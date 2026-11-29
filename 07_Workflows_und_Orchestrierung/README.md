# 07 – Workflows und Orchestrierung

## Persistenz und kontrollierte Softwarelieferung

Eine Task ist nicht bloß eine Nachricht im Chat, sondern ein persistentes Objekt mit Identität, Abhängigkeiten, Status und Artefakten. Ein Scheduler ermittelt ausführbare Tasks aus dem Abhängigkeitsgraphen, reserviert sie und delegiert an Worker. Der Zustand sollte durch erlaubte Übergänge begrenzt sein. Ein erfolgreicher Worker-Exitcode allein genügt nicht, wenn ein unabhängiges Qualitätsgate gefordert ist.

Für verteilte Ausführung ist die Abstimmung zwischen Datenbank und externen Tools schwierig. Ein Worker kann abstürzen, nachdem er eine Aktion ausgeführt, aber bevor er den neuen Zustand gespeichert hat. Das System kennt dann nicht sicher den Ausgang. Intent-IDs, Idempotency-Keys und externe Statusabfragen ermöglichen Wiederaufnahme. Ein Transactional Outbox Pattern kann den atomaren Übergang von lokalem Zustand zu einem später auszuliefernden Ereignis unterstützen; es beseitigt nicht sämtliche Duplikate beim Empfänger.

Eine Software Factory ist in diesem Handbuch ein Muster aus Spezifikation, Task-Store, isolierten Workern, Prüfungen und Integration. Es gibt keinen universellen Standard, der ein Produkt automatisch zur Factory macht. Der Agent Loop ist ein möglicher Worker innerhalb dieser Architektur. Für einmalige, risikoarme Aufgaben kann eine Factory überdimensioniert sein. Der Mehrwert liegt in der wiederholbaren Lieferung, besonders bei mehreren Aufgaben und längeren Laufzeiten.

## Architekturübersicht

```mermaid
flowchart TD
    Spezifikation --> TaskStore --> Scheduler --> Worker --> Gate --> Integration
    Worker --> Checkpoint --> TaskStore
```

## Lernmodule

- [7.1 Deterministische Workflows](01_Deterministische_Workflows.md)
- [7.2 Agentische Workflows](02_Agentische_Workflows.md)
- [7.3 Software Factories](03_Software_Factories.md)
- [7.4 Task Decomposition](04_Task_Decomposition.md)
- [7.5 Human in the Loop](05_Human_in_the_Loop.md)
- [7.6 Checkpoints](06_Checkpoints.md)

## Kapitelprojekt



Implementiere einen Zustandsautomaten mit Pending, Running, AwaitingApproval, Failed und Completed. Teste einen simulierten Neustart.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://learn.microsoft.com/agent-framework/overview

- https://modelcontextprotocol.io/docs/learn/architecture
