"""Ein Videoauftrag, zwei SQLite-Dateien und ein Absturz zwischen den Commits."""
import os
import sqlite3
import tempfile
import unittest
from contextlib import closing
from multiprocessing import get_context
from pathlib import Path


def reservieren(pfad, jetzt):
    """Logische Uhr im Test. Die Generation wechselt bei jeder Übernahme."""
    with closing(sqlite3.connect(pfad)) as db, db:
        geaendert = db.execute("""
            UPDATE tasks SET status='Running', generation=generation+1, ablauf=?
            WHERE id='A' AND (status='Pending' OR (status='Running' AND ablauf<=?))
        """, (jetzt + 10, jetzt))
        if geaendert.rowcount == 1:
            return db.execute("SELECT operation, generation FROM tasks WHERE id='A'").fetchone()
        return None


def abschliessen(pfad, generation, jetzt, beleg):
    with closing(sqlite3.connect(pfad)) as db, db:
        return db.execute("""
            UPDATE tasks SET status='Succeeded', beleg=?
            WHERE id='A' AND status='Running' AND generation=? AND ablauf>?
        """, (beleg, generation, jetzt)).rowcount == 1


def video_bestellen(ziel, operation):
    """Nur der simulierte Dienst garantiert pro Operations-ID einen Auftrag."""
    with closing(sqlite3.connect(ziel)) as db, db:
        db.execute("INSERT INTO versuche VALUES (?)", (operation,))
        db.execute("INSERT INTO auftraege(operation) VALUES (?) ON CONFLICT(operation) DO NOTHING",
                   (operation,))
        return db.execute("SELECT id FROM auftraege WHERE operation=?", (operation,)).fetchone()[0]


def worker(ordner, jetzt, absturz):
    pfad = ordner / 'tasks.db'
    operation, generation = reservieren(pfad, jetzt)
    beleg = video_bestellen(ordner / 'ziel.db', operation)
    if absturz:
        os._exit(23)  # Ziel hat bestätigt, der Task-Store kennt den Beleg noch nicht.
    if not abschliessen(pfad, generation, jetzt, beleg):
        raise RuntimeError('Lease nicht mehr gültig')


class WiederanlaufTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ordner = Path(tmp.name)
        self.pfad = self.ordner / 'tasks.db'
        self.ziel = self.ordner / 'ziel.db'
        with closing(sqlite3.connect(self.pfad)) as db, db:
            db.execute("""CREATE TABLE tasks (id TEXT PRIMARY KEY, operation TEXT UNIQUE,
                          status TEXT, generation INTEGER, ablauf INTEGER, beleg INTEGER)""")
            db.execute("INSERT INTO tasks VALUES ('A', 'video-42', 'Pending', 0, NULL, NULL)")
        with closing(sqlite3.connect(self.ziel)) as db, db:
            db.execute("CREATE TABLE versuche (operation TEXT)")
            db.execute("CREATE TABLE auftraege (id INTEGER PRIMARY KEY, operation TEXT UNIQUE)")

    def starten(self, jetzt, absturz):
        prozess = get_context('spawn').Process(target=worker, args=(self.ordner, jetzt, absturz))
        prozess.start()
        prozess.join(timeout=15)
        if prozess.is_alive():
            prozess.terminate()
            prozess.join()
            self.fail('Worker hat das Zeitlimit überschritten')
        self.assertEqual(prozess.exitcode, 23 if absturz else 0)

    def status(self):
        with closing(sqlite3.connect(self.pfad)) as db:
            return db.execute("SELECT status, generation, beleg FROM tasks WHERE id='A'").fetchone()

    def test_neustart_nach_externem_effekt(self):
        self.starten(0, absturz=True)
        self.assertEqual(self.status(), ('Running', 1, None))
        with closing(sqlite3.connect(self.ziel)) as db:
            beleg, = db.execute("SELECT id FROM auftraege WHERE operation='video-42'").fetchone()

        self.starten(10, absturz=False)
        self.assertEqual(self.status(), ('Succeeded', 2, beleg))
        with closing(sqlite3.connect(self.ziel)) as db:
            self.assertEqual(db.execute("SELECT operation FROM versuche").fetchall(),
                             [('video-42',), ('video-42',)])
            self.assertEqual(db.execute("SELECT id FROM auftraege").fetchall(), [(beleg,)])
        self.assertIsNone(reservieren(self.pfad, 20))

    def test_alte_generation_darf_nicht_abschliessen(self):
        _, alt = reservieren(self.pfad, 0)
        self.assertIsNone(reservieren(self.pfad, 9))
        self.assertFalse(abschliessen(self.pfad, alt, 10, 1))
        _, neu = reservieren(self.pfad, 10)
        self.assertFalse(abschliessen(self.pfad, alt, 11, 1))
        self.assertEqual(self.status(), ('Running', neu, None))
        self.assertTrue(abschliessen(self.pfad, neu, 11, 2))
        self.assertEqual(self.status(), ('Succeeded', neu, 2))


if __name__ == '__main__':
    unittest.main()
