# 12 – Praxisprojekte und fortgeschrittene Systeme

## Vom Prototyp zum betriebenen System

Ein praxisnahes Abschlussprojekt sollte mit einem begrenzten vertikalen Schnitt starten: eine Eingabe, ein Modelladapter, ein eng definiertes Tool, ein Zustand und ein überprüfbares Ergebnis. Dadurch werden die Schnittstellen früh getestet. Erst danach folgen weitere Tools, persistente Tasks, Retrieval, Parallelität und eine Benutzeroberfläche. Eine große Anzahl von Agenten ist kein sinnvolles erstes Akzeptanzkriterium.

Ein Langzeitauftrag besteht aus wiederaufnehmbaren Einheiten. Jede Einheit benötigt Eingaben, Output-Artefakte und einen Status, der nach einem Prozessneustart interpretierbar ist. Der nächste Modellkontext wird aus diesen Daten neu zusammengestellt. Der Prozess darf nicht davon abhängen, dass eine frühere Modellantwort noch im Kontextfenster liegt. Teste absichtlich einen Absturz zwischen zwei Schritten und überprüfe, dass kein Erfolg erfunden oder eine Nebenwirkung dupliziert wird.

Vor Produktivbetrieb werden Datenflüsse, Berechtigungen, Modellversion, Testabdeckung und Incident-Prozesse dokumentiert. Ein kontrollierter Rollout nutzt einen begrenzten Nutzerkreis oder Schattenbetrieb, bei dem keine neuen Seiteneffekte entstehen. Fachliche Qualität und Sicherheit erhalten explizite Abnahmekriterien. Ein Rückfall auf eine alte Version setzt voraus, dass Zustandsformate und Datenmigrationen berücksichtigt wurden. Das Ziel ist ein System, das sich auch ohne permanentes Vertrauen in die Sprachmodellausgabe betreiben lässt.

## Architekturübersicht

```mermaid
flowchart TD
    MVP --> Tests --> Persistenz --> SecurityReview --> Pilot --> Betrieb
    Betrieb --> Regression --> Pilot
```

## Lernmodule

- [12.1 Coding-Agent](01_Coding-Agent.md)
- [12.2 Persönlicher Assistent](02_Persönlicher_Assistent.md)
- [12.3 Agent-Orchestrator](03_Agent-Orchestrator.md)
- [12.4 Wissensplattform](04_Wissensplattform.md)
- [12.5 Langzeitaufgaben](05_Langzeitaufgaben.md)
- [12.6 Produktivbetrieb](06_Produktivbetrieb.md)

## Kapitelprojekt



Wähle eines der sechs Projekte. Verwende einen ADR, Taskgraph, Threat Model und eine Evaluation als Abschlussartefakte.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://learn.microsoft.com/agent-framework/overview

- https://genai.owasp.org/llm-top-10/

- https://opentelemetry.io/docs/
