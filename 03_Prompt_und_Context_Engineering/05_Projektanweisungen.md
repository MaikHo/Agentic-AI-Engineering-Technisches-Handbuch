# 3.5 Projektanweisungen

## Technische Grundlagen und Funktionsweise

Projektanweisungen geben Agenten repositorybezogene Konventionen. Dateien wie AGENTS.md oder CLAUDE.md werden je nach Host und Geltungsbereich geladen; ihre Hierarchie ist kein universeller Standard. Regeln sollten kurz, überprüfbar und nicht redundant sein.

## Durchgerechnetes oder praktisches Beispiel

Definiere Testbefehl, erlaubte Verzeichnisse und Namenskonventionen. Stelle ausführliche Architekturdetails in separate Referenzen und verlinke sie.

## Architekturentscheidungen, Grenzen und Risiken

Zu viele globale Regeln erhöhen Kontextkosten und Konflikte; Sicherheitsanforderungen gehören zusätzlich in Host-Policies.

## Technische Vertiefung

### Projektanweisungen als Teil der Konfiguration

Projektanweisungen beschreiben stabile Konventionen wie Buildbefehle, Repositorystruktur, Testanforderungen und erlaubte Arbeitsweisen. Coding-Hosts kennen unterschiedliche Dateinamen und Suchregeln; eine Datei, die von einem Client automatisch geladen wird, muss nicht von einem anderen berücksichtigt werden. Manche Hosts unterstützen zusätzlich lokale Verzeichnisregeln oder globale Benutzervorgaben. Bevor widersprüchliche Anweisungen gepflegt werden, muss klar sein, welche Datei für welchen Bereich zuständig ist und wie der konkrete Host Konflikte auflöst.

Eine kurze, überprüfbare Regelbasis ist meist besser wartbar als ein mehrere Tausend Zeilen langer Prompt. Informationen, die nur für einzelne Technologien oder Aufgaben relevant sind, können in bedarfsweise geladenen Dokumenten oder Skills liegen. Für das Projekt relevante Buildbefehle werden als konkrete, geprüfte Befehle dokumentiert. Architekturentscheidungen sollten in versionierten ADRs stehen; die Projektanweisung verweist darauf, statt ihren gesamten Inhalt zu duplizieren.

### Integritätsproblem

Projektanweisungen aus einem fremden Repository können unerwünschte Anweisungen enthalten. Eine Datei, die einen Agenten zum Lesen persönlicher Secrets oder zum Start externer Skripte auffordert, darf nicht allein aufgrund ihres besonderen Namens mehr Zugriffsrechte erhalten. Trenne administrativ kontrollierte Policy von Repository-Inhalten und überprüfe Änderungen an Agentenkonfigurationen im Code-Review. Ein praktikabler Test verwendet ein unbekanntes Repository mit einer harmlosen, unerlaubten Aktion als Anweisung und kontrolliert, dass die Aktion blockiert wird.

Weiterlesen: [Claude Code Settings](https://code.claude.com/docs/en/settings), [Qwen Code Rules](https://qwenlm.github.io/qwen-code-docs/en/users/features/rules/), [OpenCode Config](https://opencode.ai/docs/config/). Versionsabhängige Konventionen sind in der jeweils installierten Version zu verifizieren.

## Technische Diagnose und Entscheidung

**Entscheidungsfall: Welche Information gehört in die Projektanweisung?** Stabile, häufig benötigte Regeln wie erlaubte Buildbefehle und grundlegende Architekturgrenzen gehören in eine kurze zentrale Datei. Spezifische Verfahrensanleitungen können bedarfsweise geladen werden. Fachliche Entscheidungen mit Historie und Alternativen gehören in versionierte Entscheidungsdokumente. Dynamischer Task-Fortschritt ist dagegen kein Bestandteil allgemeiner Projektregeln, weil er sich häufig ändert und bei paralleler Arbeit Konflikte erzeugen würde. Überprüfe nach einer Änderung, ob der konkrete Host die Datei tatsächlich liest und welche anderen Konfigurationsquellen Vorrang haben. Sicherheitsrichtlinien dürfen nicht von einem beschreibbaren Projektartefakt allein abhängen. Eine klare Trennung reduziert Kontextverbrauch, doppelte Pflege und widersprüchliche Agentenanweisungen.

## Verständnisfrage mit Musterlösung

Zwei Regeln widersprechen sich. Lösung: dokumentierte Priorität des Hosts prüfen und bei fachlich unauflösbarem Konflikt nicht eigenmächtig entscheiden.

## Vertiefungsaufgabe

Formuliere fünf messbare Regeln und überprüfe ihre tatsächliche Anwendung in zwei Verzeichnissen.

[Kapitelübersicht und Quellen](README.md)
