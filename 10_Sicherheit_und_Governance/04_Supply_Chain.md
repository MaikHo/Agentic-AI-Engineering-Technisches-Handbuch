# 10.4 Supply Chain

## Technische Grundlagen und Funktionsweise

Supply-Chain-Sicherheit betrachtet Abhängigkeiten, Buildprozesse, Modelle, Plugins und Skills als potenzielle Einfallstore. Provenance und Signaturen helfen bei Herkunftsprüfung; Lockfiles machen Auflösung reproduzierbarer. SBOMs dokumentieren Komponenten.

## Durchgerechnetes oder praktisches Beispiel

Ein neuer Skill enthält ein ausführbares Skript. Prüfe Herkunft, Lizenz, Inhalt und Abhängigkeiten; teste ihn isoliert, bevor er im produktiven Host geladen wird.

## Architekturentscheidungen, Grenzen und Risiken

Gepinnte Versionen verhindern unerwartete Updates, können aber Sicherheitsupdates verzögern. Pflege einen kontrollierten Updateprozess.

## Technische Vertiefung

### Lieferkette von Modellen, Erweiterungen und Paketen

Agentensysteme beziehen nicht nur Bibliotheken, sondern häufig auch Modelle, Tokenizer, Skills, MCP-Server, Container-Images und externe Skripte. Jedes dieser Artefakte kann das Verhalten oder die Rechte eines Systems beeinflussen. Ein Modellpaket kann beispielsweise zusätzliche Konfiguration enthalten; ein Skill kann ein ausführbares Skript mitliefern; ein MCP-Server kann Daten an externe Dienste übertragen. Auch ein Paket mit einem bekannten Namen kann durch eine neue Version oder ein kompromittiertes Maintainer-Konto verändert werden.

Eine Software Bill of Materials (SBOM) erfasst Komponenten und Versionen. Für reproduzierbare Builds werden Abhängigkeiten und Images möglichst auf überprüfte Versionen oder Digests festgelegt. Hashes helfen, unbeabsichtigte Veränderungen zu erkennen; digitale Signaturen können zusätzlich die Herkunft absichern, wenn Vertrauenskette und Schlüsselmanagement korrekt sind. Lizenzprüfung bleibt ein separater Schritt. Ein Artefakt kann technisch sicher erscheinen und dennoch für die geplante Nutzung ungeeignete Bedingungen besitzen.

### Update-Prozess

Neue Versionen werden zunächst in einer Testumgebung installiert. Prüfe Release Notes, bekannte Schwachstellen, Berechtigungsänderungen und neue Netzwerkverbindungen. Führe bestehende Regressionstests und Agenten-Evals aus. Besonders bei Modellupdates kann sich Tool-Calling-Verhalten ändern, obwohl die API gleich bleibt. Ein Rollback muss die vorherige Artefaktversion und kompatible persistente Daten berücksichtigen.

Vermeide unkontrollierte Installation von Modellvorschlägen direkt in eine produktive Umgebung. Eine vom Modell genannte Bibliothek kann falsch benannt oder nicht vorhanden sein; die Quelle muss unabhängig verifiziert werden. Bei fremden Erweiterungen ist statische Prüfung des Inhalts, begrenzte Ausführung und Monitoring sinnvoll. Dokumentiere bewusst zugelassene Abhängigkeiten, damit später erkennbar bleibt, wann und warum sie eingeführt wurden.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Eine neue Erweiterung verspricht bessere Agentenfähigkeiten.** Prüfe Herkunft, konkrete Version, Lizenz, Abhängigkeiten und zusätzliche Berechtigungen. Vergleiche die angebotene Funktion mit vorhandenen Werkzeugen; möglicherweise genügt eine kleine lokale Implementierung. Installiere die Erweiterung zunächst in einer isolierten Umgebung mit künstlichen Daten. Beobachte, welche Prozesse, Dateien und Netzwerkziele sie verwendet. Führe Funktions- und Sicherheitstests durch, bevor sie in den freigegebenen Toolkatalog aufgenommen wird. Eine große Anzahl GitHub-Sterne oder ein bekannter Paketname ist kein Ersatz für eine technische Prüfung. Pinne die freigegebene Version, damit ein Update nicht unbemerkt den Code austauscht. Definiere einen Prozess für regelmäßige Überprüfung und dringende Sicherheitsupdates, statt neue Komponenten entweder grundsätzlich zu verbieten oder grundsätzlich automatisch zu akzeptieren.

## Verständnisfrage mit Musterlösung

Beweist eine gültige Signatur sichere Software? Lösung: nein, sie belegt je nach Verfahren Herkunft und Integrität.

## Vertiefungsaufgabe

Pinne Versionen, erstelle eine Komponentenliste und prüfe Abhängigkeiten, Checksums und Sicherheitsmeldungen.

[Kapitelübersicht und Quellen](README.md)
