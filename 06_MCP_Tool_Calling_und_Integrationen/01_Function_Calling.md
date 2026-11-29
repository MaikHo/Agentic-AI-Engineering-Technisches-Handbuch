# 6.1 Function Calling

## Technische Grundlagen und Funktionsweise

Function Calling lässt ein Modell eine strukturierte Funktionsabsicht ausgeben. Die Anwendung registriert Namen, Beschreibung und Parameterschema, validiert die Antwort und führt die Funktion aus. Das Modell selbst führt keinen lokalen Code aus.

## Durchgerechnetes oder praktisches Beispiel

Ein Tool `get_temperature` verlangt `sensorId` als String. Der Dispatcher validiert Schema, Existenz des Sensors und Zugriffsrecht; das Messergebnis wird als Tool-Nachricht zurückgegeben.

## Architekturentscheidungen, Grenzen und Risiken

Schemavalidierung verhindert falsche Typen, nicht fachlich unzulässige Werte. Autorisierung bleibt separat.

## Technische Vertiefung

### Vom Tool-Schema zum Seiteneffekt

Function Calling ist eine Schnittstelle, bei der das Modell neben Text einen strukturierten Funktionsvorschlag ausgeben kann. Der Host beschreibt verfügbare Funktionen mit Namen, Zweck und Parameterschema. Das Modell erzeugt einen Aufruf, der etwa einen Funktionsnamen, eine Call-ID und JSON-Argumente enthält. Es führt die Funktion nicht selbst aus. Der Host muss zuerst prüfen, ob der Name in seiner Registry existiert und die Argumente syntaktisch und fachlich gültig sind. Danach entscheidet eine unabhängige Policy über die Ausführung.

```mermaid
sequenceDiagram
 participant M as Modell
 participant H as Host
 participant P as Policy
 participant T as Tool
 M-->>H: Call-ID, Name, Argumente
 H->>H: Schema und Domänenregeln prüfen
 H->>P: Autorisierung
 P-->>H: Entscheidung
 H->>T: Ausführen falls erlaubt
 T-->>H: Strukturiertes Ergebnis
 H->>M: Ergebnis mit Call-ID
```

### Vertrag und Fehlerbehandlung

Ein Tool `get_order_status` kann eine Bestellnummer verlangen. JSON Schema prüft, ob sie als String vorliegt und ein gültiges Format besitzt. Das Backend muss zusätzlich feststellen, ob die Bestellung existiert und der aktuelle Benutzer sie sehen darf. Ein Modellargument wie `isAdmin: true` ist keine gültige Identitätsinformation. Identität und Mandant stammen aus dem authentifizierten Anwendungskontext.

Bei einem ungültigen Argument ist eine kurze, maschinenlesbare Fehlermeldung sinnvoll, damit das Modell einen korrigierten Vorschlag erzeugen kann. Bei einer nicht erlaubten Aktion darf es nicht automatisch alternative Tools mit demselben Seiteneffekt ausprobieren. Für mehrere parallele Calls ist festzulegen, ob sie unabhängig oder in bestimmter Reihenfolge ausgeführt werden müssen. Schreibende Calls benötigen besondere Vorsicht: Eine unterbrochene Antwort bedeutet nicht, dass die externe Aktion fehlgeschlagen ist. Idempotenz oder Statusabfrage muss Wiederholungen absichern.

## Technische Diagnose und Entscheidung

**Diagnose: Ein Tool erhält gültiges JSON, aber unzulässige Werte.** Ein Schema kann einen numerischen Betrag oder eine Zeichenfolge korrekt erkennen, ohne zu wissen, ob der Betrag fachlich erlaubt ist oder der referenzierte Datensatz dem Benutzer gehört. Verwende eine zweite Validierung im Anwendungsdienst. Definiere eindeutige Fehlercodes für ungültige Eingaben, fehlende Berechtigung, nicht vorhandene Ressourcen und vorübergehende Backendprobleme. Der Host kann bei einem korrigierbaren Argumentfehler einen weiteren Modellvorschlag anfordern; eine verweigerte Autorisierung darf nicht durch einen beliebigen Retry umgangen werden. Speichere bei einem Schreibzugriff die Operations-ID vor dem Aufruf. Wenn die Verbindung danach abbricht, muss die Anwendung den möglichen Seiteneffekt prüfen. So wird Function Calling zu einer kontrollierten Integrationsgrenze statt zu unüberwachter Ausführung generierter Parameter.

## Verständnisfrage mit Musterlösung

Darf ein syntaktisch gültiger Sensor-Identifier gelesen werden? Lösung: nur wenn die Policy den konkreten Sensor erlaubt.

## Vertiefungsaufgabe

Definiere ein get_status-Tool mit Task-ID als Pflichtfeld; weise unbekannte Felder und ungültige IDs ab.

[Kapitelübersicht und Quellen](README.md)
