# 05 – Skills, Commands und Hooks

## Anweisungen, Fähigkeiten und Ereignisse

Skills, Commands und Hooks lösen unterschiedliche Probleme. Ein Skill kapselt Wissen und Arbeitsweisen, ein Command stellt einen benannten Einstiegspunkt bereit, ein Hook reagiert auf ein Laufzeitereignis. Ein Tool ist wiederum eine tatsächlich aufrufbare Fähigkeit. Wer einen Sicherheitscheck nur als Skill formuliert, hat lediglich eine Empfehlung erzeugt; die Durchsetzung gehört in die Laufzeit.

Ein sinnvoller Skill besitzt eine Beschreibung, die klar von anderen Skills abgegrenzt ist, eine kompakte Anleitung und optional Referenzen oder Skripte. Progressive Disclosure funktioniert nur, wenn der Host die Metadaten tatsächlich getrennt lädt. Die Beschreibung beeinflusst die Auswahl und ist damit Teil der Benutzeroberfläche für das Modell. Zu allgemeine Beschreibungen erzeugen Überschneidungen, die zusätzliche Kontextkosten verursachen.

Beim Einsatz fremder Skills ist auch deren Inhalt als Softwarelieferkette zu behandeln. Ein referenziertes Skript kann Dateisystem, Netzwerk und Prozessumgebung nutzen. Eine standardisierte Verzeichnisstruktur sagt nichts darüber aus, ob dieses Skript vertrauenswürdig ist. Prüfe Herkunft und Lizenz, teste in einem isolierten Workspace und gewähre nur die benötigten Rechte. Für Portabilität empfiehlt sich ein neutraler fachlicher Kern mit kleinen hostspezifischen Integrationsschichten.

## Architekturübersicht

```mermaid
flowchart TD
    Metadaten --> Auswahl --> Anleitung --> Referenzen
    Laufzeit --> Hook --> Policy
```

## Lernmodule

- [5.1 Skills](01_Skills.md)
- [5.2 Discovery](02_Discovery.md)
- [5.3 Commands](03_Commands.md)
- [5.4 Hooks](04_Hooks.md)
- [5.5 Progressive Disclosure](05_Progressive_Disclosure.md)
- [5.6 Portabilität](06_Portabilität.md)

## Kapitelprojekt



Installiere den Beispielskill aus Templates/skills nur in einer Testumgebung und dokumentiere Discovery sowie manuelle Aktivierung.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://agentskills.io/specification

- https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/

- https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more
