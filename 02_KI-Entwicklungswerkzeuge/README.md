# 02 – KI-Entwicklungswerkzeuge

## Werkzeuge als Laufzeitumgebung

Die Benutzeroberfläche eines Coding-Agents ist nur eine Schicht. Darunter liegt ein Harness, der Anweisungen lädt, Modellanfragen konstruiert, Antworten interpretiert und Werkzeuge ausführt. Ein Modellserver stellt demgegenüber hauptsächlich Inferenz bereit. Wer beide Rollen verwechselt, erwartet beispielsweise von einem lokalen Modellserver eine persistente Projektverwaltung, obwohl diese erst der Host implementieren müsste.

Ein Provideradapter muss Fehler semantisch unterscheiden: Authentifizierung, fehlende Capability, Rate Limit, temporärer Transportfehler und ungültige Modellausgabe sind unterschiedliche Situationen. Ein automatischer Retry ist bei einer lesenden Modellanfrage eher vertretbar als bei einem Tool mit externer Nebenwirkung. Bei Streaming können Text und Tool-Argumente in vielen Fragmenten eintreffen; erst nach vollständiger Nachricht und Validierung darf eine Aktion ausgeführt werden.

Vergleiche Hosts mit einer kleinen, reproduzierbaren Aufgabe statt mit Marketinglisten. Die Aufgabe muss für alle denselben Repository-Stand, dieselben Eingaben, erlaubte Aktionen und Akzeptanztests besitzen. Erfasse Modell-ID, Hostversion, Anzahl der Modell- und Tool-Aufrufe, Fehler, Kosten und Laufzeit. Wenn ein Host zusätzliche Projektanweisungen lädt, ist der tatsächlich übertragene Kontext möglicherweise nicht identisch. Das ist ein Messergebnis, kein Grund, es zu verschweigen. Für die Installation und exakte Konfiguration sind die jeweiligen offiziellen Dokumentationen maßgeblich; dieses Handbuch legt keine ungetesteten CLI-Versionen fest.

## Architekturübersicht

```mermaid
flowchart TD
    Benutzer --> Host --> Adapter --> Modellserver
    Host --> Policy --> Werkzeuge
```

## Lernmodule

- [2.1 Claude Code](01_Claude_Code.md)
- [2.2 OpenCode](02_OpenCode.md)
- [2.3 Qwen Code](03_Qwen_Code.md)
- [2.4 Codex](04_Codex.md)
- [2.5 Ollama und LM Studio](05_Ollama_und_LM_Studio.md)
- [2.6 Provider und APIs](06_Provider_und_APIs.md)

## Kapitelprojekt



Vergleiche zwei Coding-Agenten an derselben kleinen Aufgabe in getrennten Git-Worktrees. Miss Testresultate, Diff-Größe und erforderliche Freigaben.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://code.claude.com/docs/en/how-claude-code-works

- https://opencode.ai/docs/agents/

- https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/

- https://github.com/openai/codex

- https://docs.ollama.com/api/introduction

- https://lmstudio.ai/docs/developer
