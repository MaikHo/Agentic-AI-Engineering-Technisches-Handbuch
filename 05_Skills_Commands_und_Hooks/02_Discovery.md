# 5.2 Discovery

## Technische Grundlagen und Funktionsweise

Discovery bestimmt, welche Skills verfügbar sind und wie ihre Metadaten dem Modell bekannt werden. Ein Host kann Beschreibungen indexieren, explizite Auswahl erlauben oder automatisch anhand des Auftrags laden. Die tatsächliche Implementierung ist hostabhängig.

## Durchgerechnetes oder praktisches Beispiel

Zwei Skills haben ähnliche Beschreibungen: Datenprüfung und Datenexport. Präzisiere den Trigger des ersten auf Validierung und des zweiten auf freigegebene Ausgabe.

## Architekturentscheidungen, Grenzen und Risiken

Falsche Aktivierung kostet Kontext und kann fachliche Fehler verursachen. Tests sollten sowohl erwartete als auch unerwünschte Aktivierungen abdecken.

## Technische Vertiefung

### Entdeckung, Auswahl und Aktivierung

Skill Discovery beschreibt zunächst, wie die Laufzeit verfügbare Skills findet und registriert. Dazu durchsucht sie konfigurierte Speicherorte, liest Metadaten und baut einen Katalog. Davon zu unterscheiden ist die Auswahl für eine konkrete Aufgabe. Je nach Host wird ein Skill automatisch durch ein Modell ausgewählt, explizit vom Benutzer aufgerufen oder durch eine deterministische Regel aktiviert. Eine automatische Auswahl ist ein Klassifikationsproblem: Zu allgemeine Beschreibungen führen zu unnötigen Aktivierungen, zu enge Beschreibungen zu übersehenen Fähigkeiten.

```mermaid
flowchart LR
 F[Skill-Verzeichnisse] --> D[Discovery und Validierung]
 D --> K[Metadaten-Katalog]
 U[Aufgabe] --> S[Auswahl]
 K --> S
 S --> L[Volltext bedarfsweise laden]
 L --> M[Agentenkontext]
```

Doppelte Namen und unterschiedliche Versionen müssen behandelt werden. Ein Host kann Prioritätsregeln, Namespaces oder eine Fehlermeldung verwenden. Im Betrieb sollte eindeutig erkennbar sein, aus welchem Verzeichnis der tatsächlich aktivierte Skill stammt. Das schützt auch gegen unbeabsichtigte Überschreibung einer geprüften Variante durch ein gleichnamiges Paket.

### Evaluation

Erstelle eine Liste mit positiven und negativen Testaufgaben. Ein Skill zur Migration von Datenbankschemata soll bei entsprechenden Aufgaben aktiviert werden, nicht aber bei einer allgemeinen Textkorrektur. Messe Precision und Recall der Aktivierung sowie zusätzliche Kontexttokens. Teste auch ungültiges YAML, fehlende Referenzen und doppelte IDs. Ein Discovery-Fehler sollte den Host nicht dazu bringen, ein beliebiges ähnlich benanntes Skript zu starten. Bei sicherheitskritischen Fähigkeiten ist explizite Aktivierung oft die bessere Alternative zur automatischen Auswahl.

## Technische Diagnose und Entscheidung

**Diagnose: Der falsche Skill wird aktiviert.** Erfasse zunächst, welche Metadaten der Host tatsächlich in den Auswahlkontext aufgenommen hat. Sind Namen und Beschreibungen eindeutig? Gibt es doppelte Pakete oder eine veraltete globale Version? Wenn zwei Skills nahezu dieselbe Aufgabe beschreiben, kann eine modellgestützte Auswahl instabil sein. Überarbeite Beschreibungen anhand klarer positiver und negativer Anwendungsfälle. Bei sicherheitsrelevanten oder teuer auszuführenden Verfahren sollte die Aktivierung explizit oder durch deterministische Kriterien erfolgen. Verwende eine kleine Konformitätssuite mit bekannten Eingaben, statt nur einzelne erfolgreiche Aufrufe zu betrachten. Prüfe zusätzlich, dass ein nicht vorhandener Skill zu einem nachvollziehbaren Fehler führt. Die automatische Auswahl darf nicht dazu führen, dass der Host unkontrolliert neue Pakete aus dem Netz installiert.

## Verständnisfrage mit Musterlösung

Wie testest du Discovery? Lösung: feste positive und negative Beispielanfragen plus Beobachtung der tatsächlich geladenen Skills.

## Vertiefungsaufgabe

Teste zehn passende und zehn unpassende Anfragen und ermittle Fehlaktivierungen.

[Kapitelübersicht und Quellen](README.md)
