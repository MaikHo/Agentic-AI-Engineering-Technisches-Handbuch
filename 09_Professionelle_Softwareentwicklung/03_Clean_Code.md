# 9.3 Clean Code

## Technische Grundlagen und Funktionsweise

Clean Code bedeutet verständliche Namen, kohärente Verantwortlichkeiten und explizite Nebenwirkungen. Bei Agentensystemen ist insbesondere die Trennung von Entscheidung, Autorisierung, Ausführung und Zustand wichtig.

## Durchgerechnetes oder praktisches Beispiel

Statt einer Methode `ProcessEverything` entstehen `BuildContext`, `DecideAsync`, `Authorize` und `ExecuteAsync`. Die Laufzeit orchestriert diese Funktionen, ohne fachliche Regeln in jeden Adapter zu kopieren.

## Architekturentscheidungen, Grenzen und Risiken

Kleine Methoden allein machen keine gute Architektur. Übertriebene Fragmentierung erschwert den Datenfluss.

## Technische Vertiefung

### Verständlichkeit als technische Eigenschaft

Clean Code bezeichnet eine Reihe von Praktiken, die Änderungen nachvollziehbar und Fehler lokalisierbar machen. Dazu gehören aussagekräftige Namen, begrenzte Verantwortlichkeiten, explizite Abhängigkeiten und überschaubare Seiteneffekte. Ein Agent kann Code sehr schnell erzeugen, doch die Geschwindigkeit sagt nichts über Wartbarkeit aus. Häufig entstehen mehrere ähnliche Helper, verschachtelte Fehlerbehandlung oder vorschnelle Abstraktionen, weil der lokale Ausschnitt plausibel erscheint, ohne die übrige Architektur ausreichend zu berücksichtigen.

Bei einem Tool Runner sollte beispielsweise die Schema-Validierung nicht zugleich HTTP-Aufrufe ausführen und Task-Zustände speichern. Diese Verantwortlichkeiten haben unterschiedliche Fehlerfälle und lassen sich separat testen. Andererseits ist eine einzige Klasse mit drei kurzen, zusammengehörenden Methoden oft verständlicher als ein System aus zahlreichen abstrahierten Kleinstklassen. Das Single-Responsibility-Prinzip beschreibt Gründe für Änderungen, nicht eine feste Anzahl von Methoden.

### Review-Kriterien

Prüfe bei generiertem Code die öffentliche API, Nullbehandlung, Ressourcenfreigabe, Abbruchsignale und Fehlersemantik. Asynchrone Methoden sollten Cancellation entlang der aufgerufenen Operationen weiterreichen. Ein `catch (Exception)` ohne sinnvolle Behandlung kann Fehler verstecken und eine falsche Erfolgsmeldung erzeugen. Für Ressourcen mit `IDisposable` oder `IAsyncDisposable` muss die Lebensdauer nachvollziehbar sein. Namenskonventionen und Formatierung können durch Analyzer und Formatter automatisiert werden; fachliche Verantwortlichkeiten benötigen Review und Tests.

Ein nützlicher Vergleich besteht darin, eine identische Funktion in zwei Varianten zu implementieren: direkt mit wenigen klaren Abhängigkeiten und mit einer umfangreichen generischen Abstraktion. Prüfe, wie leicht ein neuer Fehlerfall oder ein neuer Provider ergänzt werden kann. Entscheide anhand erwarteter Änderungen und Testaufwand statt anhand der bloßen Anzahl von Patterns.

## Technische Diagnose und Entscheidung

**Diagnose: Generierter Code enthält viele kleine Abstraktionen ohne klaren Nutzen.** Frage für jede Abstraktion, welche Variante sie kapselt, welche Abhängigkeit sie invertiert und welchen Test sie erleichtert. Wenn mehrere Klassen nur Aufrufe aneinander weiterleiten, ohne unterschiedliche Verantwortung zu besitzen, können sie möglicherweise zusammengeführt werden. Andererseits sollte ein Modul für externe HTTP-Kommunikation nicht mit fachlichen Zustandsregeln verschmolzen werden, nur um die Anzahl der Klassen zu reduzieren. Verwende konkrete Änderungsbeispiele zur Bewertung: Wie aufwendig wäre ein neuer Fehlerstatus, eine andere Datenquelle oder ein zusätzliches Tool? Prüfe dabei auch öffentliche Schnittstellen, Logging und Ressourcenfreigabe. Clean Code entsteht durch nachvollziehbare Verantwortlichkeiten und begründete Vereinfachung, nicht durch eine mechanische Anwendung möglichst vieler Entwurfsmuster.

## Verständnisfrage mit Musterlösung

Warum sollte Autorisierung getrennt von Modellentscheidung sein? Lösung: ein Modell darf nicht seine eigene Berechtigung festlegen.

## Vertiefungsaufgabe

Trenne I/O und Fachlogik einer Funktion; prüfe, ob der Test ohne Netzwerk oder Datenbank auskommt.

[Kapitelübersicht und Quellen](README.md)
