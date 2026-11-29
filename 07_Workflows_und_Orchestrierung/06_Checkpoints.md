# 7.6 Checkpoints

## Technische Grundlagen und Funktionsweise

Checkpoints speichern ausreichenden Zustand, um nach einem Absturz weiterzuarbeiten. Dazu gehören Task-ID, Phase, Versionsstand, Artefakte, Tool-Aufrufstatus und Budget. Ein Event-Log kann Ereignisse nachvollziehbar machen, ersetzt aber nicht automatisch konsistente Wiederaufnahme.

## Durchgerechnetes oder praktisches Beispiel

Vor einem externen Aufruf speichert der Host eine Intent-ID, danach das Ergebnis. Nach Neustart prüft er bei offenem Intent den externen Status, bevor er erneut ausführt.

## Architekturentscheidungen, Grenzen und Risiken

Exactly-once ist über unabhängige Systeme schwer zu garantieren. At-least-once mit idempotenten Operationen ist ein häufig robuster Ansatz.

## Technische Vertiefung

### Persistenter Zustand, Idempotenz und Wiederaufnahme

Ein Checkpoint speichert genügend Informationen, um nach einem Prozessabsturz an einer wohldefinierten Grenze fortzufahren. Dazu gehören Task-ID, Zustand, Eingabeartefakte, ausgeführte Aktionen, Ergebnisse und Versionen. Ein Dateisystem-Snapshot allein kennt nicht den Status externer Aktionen. Eine Datenbanktransaktion kann interne Zustandsänderungen atomar speichern, umfasst aber nicht automatisch einen externen HTTP-Dienst.

Betrachte einen Worker, der ein Ticket über eine API erstellt und danach seinen Fortschritt speichert. Stürzt er zwischen beiden Operationen ab, ist das Ticket möglicherweise vorhanden, obwohl der Task-Store weiterhin „nicht ausgeführt“ meldet. Ein blinder Retry kann ein Duplikat erzeugen. Falls der Dienst Idempotency Keys unterstützt, verwendet der Worker bei jeder Wiederholung dieselbe Operations-ID. Alternativ muss er den externen Status prüfen und einen unklaren Fall zur Klärung markieren. Das Ziel ist ein kontrollierter fachlicher Effekt, nicht die unrealistische Annahme, dass jeder verteilte Aufruf garantiert genau einmal stattfindet.

### Transaktionale Zustandsübergänge

Speichere die Absicht vor der Ausführung, danach Ergebnis und Übergang. Ein Outbox-Muster kann eine interne Zustandsänderung und eine zu versendende Nachricht in derselben Datenbanktransaktion erfassen. Der Publisher verarbeitet die Outbox anschließend erneut zustellbar; der Empfänger benötigt Deduplizierung. Für lokale Dateiänderungen bieten ein isolierter Workspace und überprüfbare Dateihashes eine einfachere Lösung.

**Fehlerinjektion:** Beende den Worker absichtlich vor dem externen Aufruf, nach dem Aufruf und vor dem finalen Statusupdate. Prüfe für jede Grenze, ob der Wiederanlauf den Zustand korrekt rekonstruiert und keine bereits bestätigte Wirkung unkontrolliert wiederholt.

## Technische Diagnose und Entscheidung

**Diagnose: Ein wiederaufgenommener Lauf erzeugt doppelte Artefakte.** Prüfe, ob die Ausführung eine stabile Operations-ID besitzt und ob der Zustand vor und nach dem Seiteneffekt getrennt gespeichert wurde. Ein Checkpoint, der erst am Ende eines langen Tasks geschrieben wird, kann viele bereits ausgeführte Schritte verlieren. Feinere Checkpoint-Grenzen reduzieren Wiederholungen, erhöhen jedoch Persistenzaufwand. Wähle Grenzen vor allem an fachlich relevanten oder externen Seiteneffekten. Wenn ein Dienst keine Idempotenz unterstützt, muss der Runner den Ergebnisstatus vor einem Retry abgleichen oder zur Klärung stoppen. Ein lokaler Dateihash kann für deterministische Artefakte genügen; er ersetzt keine externe Statusprüfung. Dokumentiere bei jedem Task, welche Schritte erneut ausführbar und welche nur nach Verifikation wiederholbar sind.

## Verständnisfrage mit Musterlösung

Was bedeutet ein offener Intent? Lösung: Ausführung unbekannt; erst abgleichen, nicht blind wiederholen.

## Vertiefungsaufgabe

Simuliere einen Abbruch nach erfolgreichem Toolaufruf, vor Statusspeicherung; verwende einen stabilen Idempotenzschlüssel.

[Kapitelübersicht und Quellen](README.md)
