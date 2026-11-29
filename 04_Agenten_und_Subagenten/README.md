# 04 – Agenten und Subagenten

## Die Agentenlaufzeit als Zustandsautomat

Ein Agent kann formal als Folge von Zustandsübergängen verstanden werden. Zu Beginn steht ein Auftragszustand mit Ziel und Budget. Die Modellentscheidung ist ein Vorschlag für einen Übergang, nicht der Übergang selbst. Der Host prüft den Vorschlag, führt gegebenenfalls eine Aktion aus und persistiert das Ergebnis. Erst dann steht der neue Zustand fest. Diese Trennung ermöglicht deterministische Tests mit Fake-Modellen.

Es ist hilfreich, die Entscheidung als diskriminierte Union zu modellieren: FinalResponse, ToolRequest oder Clarification. Ungültige Ausgaben werden zu einem expliziten Fehlerzustand. Eine finale Antwort kann zwar einen Abschluss anfragen, aber ein unabhängiger Verifikator entscheidet, ob die Akzeptanzkriterien erfüllt sind. Dadurch verhindert der Host, dass das Modell einen gescheiterten Test durch bloße Formulierung in einen Erfolg verwandelt.

Bei parallelen Agenten entsteht zusätzlich ein Koordinationsproblem. Unterschiedliche Kontexte führen zu unterschiedlichen Ansichten des Systems. Ein Supervisor sollte keine Wahrheit per Mehrheitsabstimmung bestimmen, sondern Resultate mit Belegen zusammenführen. Bei gemeinsamen Schreiboperationen sind Versionen oder isolierte Workspaces erforderlich. Plane bei jedem Subauftrag auch den Fehlerfall ein: Was passiert bei fehlendem Ergebnis, Timeout oder widersprüchlicher Empfehlung? Ein robustes System ist nicht daran erkennbar, dass im Erfolgsfall viele Agenten miteinander sprechen, sondern daran, dass Fehler begrenzt und nachvollziehbar bleiben.

## Architekturübersicht

```mermaid
flowchart TD
    Start --> Entscheiden --> Autorisieren --> Ausführen --> Prüfen
    Prüfen --> Entscheiden
    Prüfen --> Abschluss
```

## Lernmodule

- [4.1 Agentenarchitektur](01_Agentenarchitektur.md)
- [4.2 Agent Loop](02_Agent_Loop.md)
- [4.3 Rollen](03_Rollen.md)
- [4.4 Delegation](04_Delegation.md)
- [4.5 Multi-Agent-Systeme](05_Multi-Agent-Systeme.md)
- [4.6 Abbruchbedingungen](06_Abbruchbedingungen.md)

## Kapitelprojekt



Führe Beispiele/AgentLoop aus und untersuche Erfolg, verbotenen Toolaufruf sowie Budgetabbruch.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://learn.microsoft.com/agent-framework/overview

- https://code.claude.com/docs/en/how-claude-code-works
