# 9.4 Git-Workflows

## Technische Grundlagen und Funktionsweise

Git speichert Snapshots und deren Historie; Branches sind bewegliche Referenzen. Agentenarbeit sollte in isolierten Branches oder Worktrees erfolgen, mit kleinen Diffs und reproduzierbaren Tests. Integration ist ein eigener, kontrollierter Schritt.

## Durchgerechnetes oder praktisches Beispiel

Zwei Tasks arbeiten in getrennten Worktrees auf derselben Basis. Vor Integration prüft ein Gate den Diff, Zielbranch und Konflikte. Ein Merge kann semantische Konflikte auch ohne Textkonflikt enthalten.

## Architekturentscheidungen, Grenzen und Risiken

Automatische Commits sind nachvollziehbar, können aber versehentlich Secrets enthalten. Prüfe Staging und ignorierte Dateien.

## Technische Vertiefung

### Git als nachvollziehbare Integrationsgrenze

Git speichert versionierte Zustände und Beziehungen zwischen Commits. Ein Branch ist im Kern eine bewegliche Referenz auf einen Commit, kein separater vollständiger Dateispeicher. Arbeitsverzeichnis, Staging Area und Repository besitzen unterschiedliche Zustände. Ein Agent, der Dateien ändert, hat damit noch nichts committed oder veröffentlicht. Diese Trennung ist für sichere Automatisierung wichtig: Ein Patch kann zunächst lokal geprüft werden, während Push und Merge gesonderten Berechtigungen unterliegen.

Bei paralleler Agentenarbeit können separate Worktrees oder Arbeitskopien Änderungen isolieren. Jeder Task erhält eine feste Ausgangsrevision und einen eigenen Arbeitsbereich. Vor der Integration wird geprüft, ob die Zielrevision inzwischen geändert wurde und ob neue Konflikte entstehen. Ein textuell konfliktfreier Merge beweist keine fachliche Kompatibilität. Deshalb laufen Integrationstests auf dem tatsächlich zusammengeführten Zustand.

### Kontrollierter Ablauf

```bash
git status --short
git diff --stat
git diff --check
git diff
```

Diese Befehle dienen der lesenden Kontrolle. Sie ersetzen keine fachliche Abnahme. Untracked Dateien erscheinen beispielsweise nicht im gewöhnlichen `git diff`; `git status` zeigt sie an. Prüfe auch Änderungen an Tests, Buildskripten, CI-Konfiguration und Abhängigkeiten. Ein Agent sollte nicht durch Reset oder Force-Push fremde Änderungen beseitigen. Branch Protection, Reviews und CI-Gates bleiben unabhängig von der Modellentscheidung aktiv.

Für die Wiederaufnahme speichert der Task-Store die Ausgangsrevision und den aktuellen Artefaktstatus. Ein Commit sollte eine nachvollziehbare, zusammengehörende Änderung repräsentieren. Ein automatischer Commit kann nützlich sein, wenn Scope und Freigabe geklärt sind; das Veröffentlichen auf einem gemeinsamen Remote ist ein separater Seiteneffekt. Referenz: [Git Documentation](https://git-scm.com/docs).

## Technische Diagnose und Entscheidung

**Diagnose: Zwei unabhängig erfolgreiche Branches schlagen nach dem Merge fehl.** Prüfe gemeinsame Abhängigkeiten und Änderungen an öffentlichen Verträgen. Ein Agent kann eine Schnittstelle ändern, während ein anderer eine neue Verwendung der alten Schnittstelle implementiert. Git erkennt diesen fachlichen Konflikt möglicherweise nicht als Textkonflikt. Verknüpfe solche Änderungen im Task-Graph und definiere Integrationstests für den gemeinsamen Zustand. Vor einem Merge muss der tatsächliche Zielcommit bekannt sein. Verwende eine neue temporäre Integrationsumgebung, um die zusammengeführten Änderungen zu prüfen, statt einen produktiven Branch als Versuchsumgebung zu nutzen. Wenn der Zielbranch inzwischen weiterentwickelt wurde, ist eine erneute Prüfung erforderlich. Ein erfolgreicher Unit-Test auf einem früheren Branch ist keine Garantie, dass die neue Gesamtkonfiguration korrekt funktioniert.

## Verständnisfrage mit Musterlösung

Bedeutet konfliktfreier Merge korrekten Code? Lösung: nein, Integrationstests sind erforderlich.

## Vertiefungsaufgabe

Vergleiche git diff und git diff --check; übernimm Änderungen erst nach Tests und fachlichem Review.

[Kapitelübersicht und Quellen](README.md)
