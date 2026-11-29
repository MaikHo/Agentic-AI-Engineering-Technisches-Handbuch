# 6.3 C#-Server

## Technische Grundlagen und Funktionsweise

Ein C#-MCP-Server sollte Domänenlogik von Transport und Tool-Registrierung trennen. Ein Handler validiert Eingaben und delegiert an einen injizierten Dienst. Cancellation und typisierte Fehler gehören in die API-Grenze.

## Durchgerechnetes oder praktisches Beispiel

Implementiere `IInventoryReader.GetStockAsync` als testbare Schnittstelle. Der MCP-Handler nimmt eine Artikel-ID entgegen und liefert einen strukturierten Lagerbestand. Ein Fake liefert im Test einen festen Wert ohne Datenbank.

## Architekturentscheidungen, Grenzen und Risiken

SDK-Attribute und Startup-Code ändern sich zwischen Versionen. Pinne die verwendete SDK-Version und prüfe offizielle Beispiele statt Signaturen zu erraten.

## Technische Vertiefung

### Domänenlogik vom Protokolladapter trennen

Ein MCP-Server in C# sollte nicht sämtliche Fachlogik direkt in Methoden implementieren, die über das Protokoll aufgerufen werden. Besser ist ein schmaler Adapter, der Eingaben validiert und einen Anwendungsdienst verwendet. Dieser Dienst ist auch außerhalb des MCP-Kontexts testbar. Ein Repository-Port oder HTTP-Client kapselt den eigentlichen Datenzugriff. So lassen sich Protokollversion, Transport und Backend unabhängig weiterentwickeln.

```csharp
public sealed record StatusResult(string Id, string State);

/// <summary>Provides authorized, read-only status lookup.</summary>
public interface IStatusService
{
    /// <summary>Returns the status visible to the current caller.</summary>
    Task<StatusResult?> GetAsync(string id, CancellationToken cancellationToken);
}
```

Das Interface ist absichtlich SDK-neutral. Ein konkreter MCP-Adapter bindet die Methode an die aktuelle Serverregistrierung des gewählten SDKs. Benutzeridentität und Mandant müssen im Dienst aus einem vertrauenswürdigen, vom Host gesetzten Kontext stammen. Sie dürfen nicht frei vom Modell als Argument vorgegeben werden. Der Dienst gibt bei fehlender Berechtigung keinen fremden Datensatz zurück. Fehlerobjekte sollten keine Connection Strings, Stacktraces oder interne Geheimnisse enthalten.

### Tests und Transport

Unit-Tests prüfen Formatvalidierung, vorhandene und nicht vorhandene IDs, Berechtigungsverweigerung und Cancellation. Integrationstests starten den Server mit einer Testdatenquelle und rufen die registrierten Funktionen über einen echten MCP-Client auf. Ein STDIO-Server muss Diagnosen getrennt von den JSON-RPC-Nachrichten ausgeben. Ein HTTP-Server benötigt ein Authentifizierungs- und Autorisierungskonzept. Pinne SDK-Version und Protokollrevision; übernimm keine Registrierungsattribute aus einer zufälligen älteren Anleitung. Das Beispiel ist ein Architekturbaustein, kein vollständiger Server. Quelle: [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk).

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Ein vorhandener Anwendungsdienst soll über MCP erreichbar werden.** Beginne mit dem bereits getesteten Fachvertrag. Der Protokolladapter übersetzt Eingaben in diesen Vertrag und serialisiert das Ergebnis; er sollte nicht die Geschäftsregeln duplizieren. Verwende Dependency Injection am Composition Root, um Datenquelle und Autorisierungskontext korrekt zu konfigurieren. Wenn der Dienst bisher nur in einer internen Anwendung aufgerufen wurde, überprüfe seine Annahmen zu Identität und Eingabevalidierung erneut. Eine neu veröffentlichte Schnittstelle kann mit unerwarteten Daten und hoher Aufruffrequenz konfrontiert werden. Pinne die SDK-Version und dokumentiere unterstützte Transporte. Teste den Dienst zunächst direkt und danach den gesamten MCP-Pfad. Dadurch lässt sich ein Fehler im Protokolladapter von einem Fehler im Domänenmodell unterscheiden.

## Verständnisfrage mit Musterlösung

Wie testest du die Fachlogik ohne MCP-Verbindung? Lösung: Dienst direkt mit Fake-Abhängigkeiten instanziieren.

## Vertiefungsaufgabe

Implementiere einen Statusdienst hinter einem Interface; teste ihn ohne MCP und überprüfe anschließend die Tool-Discovery mit einem Client.

[Kapitelübersicht und Quellen](README.md)
