# 06 – MCP, Tool Calling und Integrationen

## Protokollgrenzen und Tool-Verträge

Bei Function Calling sind drei Schnittstellen beteiligt: Modell-API, interne Tool-Registry und eigentlicher Tool-Backend-Vertrag. Ein Modell kann einen Funktionsnamen und Argumente erzeugen; der Host muss daraus einen autorisierten Aufruf machen. Ein Fehler in der Modell-API ist daher nicht automatisch ein Fehler im MCP-Server. Die Trennung erleichtert das Debugging.

MCP verwendet JSON-RPC-Nachrichten. Eine Anfrage hat eine Methode und bei erwarteter Antwort eine ID. Antworten korrelieren über die ID; Fehler werden strukturiert dargestellt. Je nach Revision gelten unterschiedliche Regeln für Discovery, Transport und Metadaten. Der 2025-11-25-Lifecycle mit initialize und initialized ist nicht unverändert auf die Revision 2026-07-28 übertragbar, deren zustandsloser Kern und per-request Metadaten in der offiziellen Spezifikation erläutert werden. Eine Implementierung muss eine konkrete unterstützte Revision wählen. Die Beispiele im Handbuch illustrieren die Trennung der Verantwortlichkeiten, nicht einen vollständigen Wire-Trace für jede Revision.

Der wichtigste Vertrag eines Tools umfasst Name, Zweck, Parameterschema, Fehlersemantik, Seiteneffekte und Autorisierungsbedingungen. Schema und Beschreibung müssen zusammenpassen. Ein Tool namens search sollte nicht überraschend Dateien schreiben. Bei unbekannten Argumenten oder zu großer Ausgabe ist eine klare Fehlermeldung sinnvoll. Der Host muss eine begrenzte Ausgabe zurückführen können, beispielsweise eine Zusammenfassung mit Referenz auf ein vollständiges Artefakt. Für Datenbanken sind eng definierte Domänenoperationen oft sicherer als ein universeller SQL-Endpunkt.

## Architekturübersicht

```mermaid
flowchart TD
    Modell --> Host --> Policy --> MCP-Client --> MCP-Server --> Dienst
    Dienst --> MCP-Server
```

## Lernmodule

- [6.1 Function Calling](01_Function_Calling.md)
- [6.2 MCP](02_MCP.md)
- [6.3 C#-Server](03_C%23-Server.md)
- [6.4 Shell](04_Shell.md)
- [6.5 Datenbanken](05_Datenbanken.md)
- [6.6 Berechtigungen](06_Berechtigungen.md)

## Kapitelprojekt



Entwirf einen MCP-Server mit genau einem lesenden Tool. Dokumentiere Eingabeschema, Bedrohungsmodell, Transport und Integrationstest.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://modelcontextprotocol.io/docs/learn/architecture

- https://github.com/modelcontextprotocol/csharp-sdk

- https://learn.microsoft.com/agent-framework/overview
