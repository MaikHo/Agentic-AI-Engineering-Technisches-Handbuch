# 3.2 Strukturierte Anweisungen

## Technische Grundlagen und Funktionsweise

Strukturierte Anweisungen trennen Ziel, Eingaben, Randbedingungen und überprüfbare Akzeptanzkriterien. JSON-Schemas können Ausgabeformen begrenzen, jedoch nicht die fachliche Korrektheit erzwingen. Beispiele helfen bei Mehrdeutigkeit, können aber unerwünschte Muster verankern.

## Durchgerechnetes oder praktisches Beispiel

Statt 'analysiere die Datei' verwende 'ermittle Anzahl fehlerhafter Datensätze, nenne Zeilennummern, ändere keine Datei; Ausgabe als JSON mit count und rows'. Prüfe danach, ob count der Länge von rows entspricht.

## Architekturentscheidungen, Grenzen und Risiken

Strenge Schemas können flexible Antworten erschweren; für Menschen geeignete Prosa und maschinenlesbare Ergebnisse getrennt erzeugen.

## Technische Vertiefung

### Anweisungen als überprüfbare Verträge

Ein guter Prompt enthält nicht zwangsläufig möglichst viele Regeln. Entscheidend ist, welche Informationen eine Aufgabe benötigt und welche Entscheidungen dem Modell überlassen werden. Ein Auftrag sollte Ziel, Eingangsdaten, Änderungsbereich, erwartete Ausgabe und Akzeptanzkriterien trennen. „Erstelle eine professionelle Analyse“ beschreibt eine subjektive Erwartung. „Liste alle öffentlichen Methoden mit fehlender XML-Dokumentation auf; liefere Pfad und Methodensignatur; ändere keine Dateien“ ist hingegen konkret überprüfbar.

Strukturierte Ausgabe kann durch ein JSON-Schema unterstützt werden. Ein Schema stellt etwa sicher, dass ein Feld `confidence` eine Zahl ist oder ein Status aus einer festen Menge stammt. Es beweist aber nicht, dass der Zahlenwert sinnvoll oder eine Fundstelle korrekt ist. Ergänze fachliche Prüfungen: Existiert der angegebene Pfad? Liegt er innerhalb des Projekts? Stimmt der Zeilenbereich? Bei einer automatisierten Weiterverarbeitung dürfen unbekannte Felder, unerwartete Größen und fehlende Pflichtwerte nicht unkontrolliert in weitere Tools gelangen.

### Muster für eine reproduzierbare Aufgabe

```yaml
objective: Dokumentiere öffentliche Schnittstellen
inputs: [src/]
allowed_actions: [list_files, read_file]
output: [{path: string, symbol: string, missing: string}]
acceptance: Jede Fundstelle muss im Quelltext verifizierbar sein
```

Dieses YAML ist ein didaktischer Aufgabenvertrag, keine Konfiguration eines bestimmten Agenten. Die Felder `allowed_actions` müssen durch den Host tatsächlich durchgesetzt werden. Eine reine Übernahme in den Prompt ist unzureichend. A/B-Tests sollten nur eine Prompt-Eigenschaft gleichzeitig ändern. Erhebe die Qualität über einen festen Satz von Aufgaben und eine unabhängige Bewertung. Few-shot-Beispiele sind hilfreich, wenn Format und gewünschte Klassifikation sonst mehrdeutig bleiben; sie kosten allerdings Kontext und können unerwünschte Muster aus den Beispielen verstärken.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Freitext oder strukturierte Ausgabe?** Für eine menschliche Erklärung ist Freitext meist geeignet. Für einen nachgelagerten Workflow, der aus einem Ergebnis Aktionen ableitet, benötigt die Anwendung einen definierten Vertrag. Wähle die kleinste notwendige Feldmenge und verwende feste Werte für Status oder Aktionstyp. Erlaube optional ein separates Feld für Begründung, das nicht als ausführbarer Befehl interpretiert wird. Ein erfolgreich validiertes JSON kann immer noch eine nicht existierende Ressource referenzieren. Prüfe deshalb Beziehungen und Fachregeln nach dem Parsen. Wenn ein Modell das Schema wiederholt nicht erfüllt, verwende einen begrenzten Korrekturversuch oder einen kontrollierten Fehler. Stille Konvertierungen können wichtige Informationen verfälschen und sollten nachvollziehbar sein.

## Verständnisfrage mit Musterlösung

Warum reicht ein gültiges JSON nicht? Lösung: Syntax und Schema prüfen Form, nicht die Wahrheit der enthaltenen Werte.

## Vertiefungsaufgabe

Ersetze „verbessere Code“ durch „beseitige Duplikation in Parser X, erhalte API und führe bestehende Tests aus“.

[Kapitelübersicht und Quellen](README.md)
