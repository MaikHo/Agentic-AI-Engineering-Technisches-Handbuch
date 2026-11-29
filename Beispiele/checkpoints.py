"""Lokales Lehrbeispiel: persistente Tasks und atomare Reservierung.
Keine externen Nebenwirkungen; abgelaufene Leases werden bewusst nicht neu vergeben.
"""
import sqlite3
import tempfile
import unittest
from pathlib import Path


class TaskStore:
    def __init__(self, path):
        self.path = path
        with sqlite3.connect(path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS tasks (id TEXT PRIMARY KEY, state TEXT NOT NULL, worker TEXT)')

    def add(self, task_id):
        with sqlite3.connect(self.path) as db:
            db.execute("INSERT INTO tasks VALUES (?, 'Pending', NULL)", (task_id,))

    def reserve(self, task_id, worker):
        with sqlite3.connect(self.path) as db:
            result = db.execute("UPDATE tasks SET state='Running', worker=? WHERE id=? AND state='Pending'", (worker, task_id))
            return result.rowcount == 1

    def finish(self, task_id, worker):
        with sqlite3.connect(self.path) as db:
            result = db.execute("UPDATE tasks SET state='Succeeded' WHERE id=? AND state='Running' AND worker=?", (task_id, worker))
            return result.rowcount == 1

    def status(self, task_id):
        with sqlite3.connect(self.path) as db:
            return db.execute('SELECT state FROM tasks WHERE id=?', (task_id,)).fetchone()[0]


class StoreTests(unittest.TestCase):
    def test_resume_and_ownership(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'tasks.db'
            store = TaskStore(path)
            store.add('A')
            self.assertTrue(store.reserve('A', 'worker1'))
            restarted = TaskStore(path)
            self.assertEqual(restarted.status('A'), 'Running')
            self.assertFalse(restarted.reserve('A', 'worker2'))
            self.assertFalse(restarted.finish('A', 'worker2'))
            self.assertTrue(restarted.finish('A', 'worker1'))
            self.assertEqual(store.status('A'), 'Succeeded')


if __name__ == '__main__':
    unittest.main()
