# 10 – Sicherheit und Governance

## Sicherheit als externe Invariante

Ein Threat Model beginnt mit Assets, Akteuren und Vertrauensgrenzen. Assets können Quellcode, Zugangsdaten, personenbezogene Daten, Systemverfügbarkeit und fachliche Integrität sein. Die Grenzen verlaufen nicht nur zwischen Client und Server, sondern auch zwischen Benutzerauftrag, externen Dokumenten, Modellantwort und Toolausführung. Ein Angreifer muss nicht direkt mit dem Modell sprechen, wenn er einen vom Agenten gelesenen Inhalt manipulieren kann.

Defense-in-Depth kombiniert mehrere voneinander unabhängige Maßnahmen. Das Modell erhält minimale Daten und passende Anweisungen; ein Policy-Checker validiert jede Aktion; ein isolierter Prozess begrenzt mögliche Schäden; Netzwerkregeln verhindern unzulässige Ziele; Audit-Ereignisse ermöglichen Untersuchung. Keine dieser Maßnahmen allein deckt alle Fehlerklassen ab. Insbesondere kann ein Modell keine zuverlässige Sicherheitsentscheidung über seine eigenen Rechte treffen.

Bei Freigaben ist die Bindung an die tatsächliche Aktion entscheidend. Wenn ein Benutzer eine bestimmte Operation autorisiert, muss eine spätere Änderung von Ziel, Inhalt oder Ressourcen eine neue Bewertung auslösen. Bei externen Nebenwirkungen ist auch ein Timeout kritisch: die Aktion könnte trotz fehlender Antwort abgeschlossen sein. Ein guter Sicherheitsentwurf betrachtet Prävention, Erkennung und Wiederherstellung gemeinsam. Rechtliche Anforderungen und Lizenzpflichten hängen vom konkreten Einsatz ab und müssen gesondert bewertet werden.

## Architekturübersicht

```mermaid
flowchart TD
    UntrustedData --> Modell --> Anfrage --> Policy --> Sandbox --> Ressource
    Policy --> Audit
    Sandbox --> Audit
```

## Lernmodule

- [10.1 Sandbox](01_Sandbox.md)
- [10.2 Berechtigungen](02_Berechtigungen.md)
- [10.3 Secrets](03_Secrets.md)
- [10.4 Supply Chain](04_Supply_Chain.md)
- [10.5 Datenschutz und Lizenzen](05_Datenschutz_und_Lizenzen.md)
- [10.6 Autonome Agenten](06_Autonome_Agenten.md)

## Kapitelprojekt



Erstelle ein Threat Model mit Datenflüssen und fünf Missbrauchsfällen. Definiere für jeden einen automatisierten Kontrolltest.

## Abnahmecheckliste

- [ ] Ich kann die sechs Konzepte erklären und voneinander abgrenzen.

- [ ] Ich habe die Praxisaufgaben mit dokumentierten Ergebnissen überprüft.

- [ ] Ich habe Fehlerfälle und Grenzen festgehalten.


## Quellen und Vertiefung

- https://genai.owasp.org/llm-top-10/

- https://modelcontextprotocol.io/docs/learn/architecture
