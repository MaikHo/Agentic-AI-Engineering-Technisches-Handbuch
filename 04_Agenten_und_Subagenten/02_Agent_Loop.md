# 4.2 Agent Loop

## Technische Grundlagen und Funktionsweise

Ein Agent Loop implementiert wiederholte Zustandsübergänge: Kontext bauen, Modell aufrufen, Antwort validieren, Aktion autorisieren, Tool ausführen, Ergebnis speichern. Der Abschluss ist ein eigener Zustand und benötigt ein überprüfbares Kriterium.

## Durchgerechnetes oder praktisches Beispiel

Ein Controller erlaubt maximal zehn Iterationen und stoppt bei erfolgreichem Akzeptanztest. Bei ungültigem JSON wird ein typisierter Fehler zurückgegeben und höchstens einmal erneut versucht.

## Architekturentscheidungen, Grenzen und Risiken

Ein unbeschränkter Loop kann sich wiederholen, Geld verbrauchen oder dieselbe Nebenwirkung mehrfach auslösen.

## Technische Vertiefung

### Der Loop als Zustandsautomat

Ein einfacher Agent Loop wiederholt Modellaufruf, Toolprüfung und Ausführung, bis ein Abschlusskriterium erreicht ist. In einer robusten Implementierung ist jede Iteration jedoch ein expliziter Übergang. Zustände können `Thinking`, `AwaitingApproval`, `Executing`, `Validating` und `Completed` sein. Ein Netzwerkfehler während der Inferenz erfordert einen anderen Übergang als ein unklarer Zustand nach einem externen Schreibzugriff. Ein universelles `while (true)` mit Fehlerbehandlung durch erneuten Modellaufruf reicht deshalb nicht aus.

```mermaid
stateDiagram-v2
 [*] --> Thinking
 Thinking --> AwaitingApproval: Freigabe nötig
 Thinking --> Executing: erlaubt
 AwaitingApproval --> Executing: genehmigt
 AwaitingApproval --> Failed: abgelehnt
 Executing --> Thinking: Ergebnis
 Thinking --> Validating: Abschlussvorschlag
 Validating --> Completed: akzeptiert
 Validating --> Thinking: korrigierbar
 Thinking --> Failed: Budget erschöpft
 Completed --> [*]
 Failed --> [*]
```

Ein Loop benötigt mehrere unabhängige Budgets: Anzahl von Modellaufrufen, Ausgabetokens, Tool-Aufrufen, Zeit und gegebenenfalls Geld. Ein Fehler darf nicht unbegrenzt denselben Versuch auslösen. Speichere zu jedem Übergang den Grund, damit später erkennbar ist, ob das Modell den Abschluss vorgeschlagen hat oder der Host wegen einer Grenze gestoppt hat. Bei Benutzerfreigaben sollte der Worker warten können, ohne ständig neue Modellrequests zu erzeugen.

**Testfall:** Ein Fake-Modell schlägt immer wieder denselben erfolglosen Tool-Aufruf vor. Der Host muss nach dem Wiederholungs- oder Schrittlimit mit einem eindeutigen Status enden. Das Modell darf diese Grenze nicht durch eine Nachricht neu definieren.

## Technische Diagnose und Entscheidung

**Diagnose: Der Agent wiederholt eine fehlerhafte Aktion ohne Fortschritt.** Speichere pro Iteration den Entscheidungstyp, normalisierte Argumente und einen Hash des relevanten Arbeitszustands. Wenn dieselbe Aktion ohne Zustandsänderung wiederholt denselben Fehler erzeugt, sollte der Runner eine Korrekturstrategie oder einen Stopp auslösen. Ein allgemeines Retry für jeden Fehler ist ungeeignet. Ein Netzwerk-Timeout kann vorübergehend sein; ein nicht erlaubtes Tool bleibt auch beim nächsten Versuch nicht erlaubt. Prüfe außerdem, ob der Agent verständliche Fehlercodes erhält oder lediglich ein generisches „failed“. Eine klare Fehlermeldung kann gezielte Korrektur ermöglichen. Ein explizites Schrittlimit bleibt notwendig, weil ein Modell auch immer neue Varianten desselben erfolglosen Versuchs erzeugen kann.

## Verständnisfrage mit Musterlösung

Der Agent wiederholt denselben fehlgeschlagenen Tool-Aufruf dreimal. Lösung: Wiederholungsfingerprint und begrenzte Retry-Policy einsetzen.

## Vertiefungsaufgabe

Nutze einen Fake-Modelclient, der erst einen Toolaufruf und dann eine Abschlussentscheidung liefert.

[Kapitelübersicht und Quellen](README.md)
