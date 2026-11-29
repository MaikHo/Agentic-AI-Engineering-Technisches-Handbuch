"""Didaktische exakte Kosinus-Suche mit vorangestelltem Zugriffsschutz.
Keine echten Embeddings, keine produktive Authentifizierung. Python-Standardbibliothek.
"""
from dataclasses import dataclass
from math import hypot, isfinite
import unittest


@dataclass(frozen=True)
class Document:
    id: str
    vector: tuple[float, ...]
    allowed_users: frozenset[str]


def cosine(a: tuple[float, ...], b: tuple[float, ...]) -> float:
    if len(a) != len(b) or not a or not all(isfinite(x) for x in (*a, *b)):
        raise ValueError('Vektoren müssen endlich und gleichdimensional sein')
    norm_a, norm_b = hypot(*a), hypot(*b)
    if norm_a == 0 or norm_b == 0:
        raise ValueError('Kosinusähnlichkeit für Nullvektoren nicht definiert')
    return sum((x / norm_a) * (y / norm_b) for x, y in zip(a, b))


def search(query, documents, authenticated_user, k=3):
    if k < 1:
        raise ValueError('k muss positiv sein')
    # In echten Systemen stammt die Identität aus dem authentifizierten Kontext.
    candidates = ((doc.id, cosine(query, doc.vector)) for doc in documents
                  if authenticated_user in doc.allowed_users)
    return sorted(candidates, key=lambda x: (-x[1], x[0]))[:k]


class SearchTests(unittest.TestCase):
    def setUp(self):
        self.docs = [Document('private', (1, 0), frozenset({'bob'})),
                     Document('public', (.8, .2), frozenset({'alice', 'bob'})),
                     Document('other', (0, 1), frozenset({'alice'}))]

    def test_cosine(self):
        self.assertAlmostEqual(cosine((1, 2), (2, 4)), 1)
        self.assertAlmostEqual(cosine((1, 0), (0, 1)), 0)

    def test_invalid(self):
        for pair in [((0, 0), (1, 2)), ((1,), (1, 2)), ((float('nan'),), (1,))]:
            with self.assertRaises(ValueError):
                cosine(*pair)

    def test_filter_before_ranking(self):
        self.assertEqual(search((1, 0), self.docs, 'alice', 1)[0][0], 'public')
        self.assertEqual(search((1, 0), self.docs, 'bob', 1)[0][0], 'private')
        self.assertEqual(search((1, 0), self.docs, 'unknown'), [])


if __name__ == '__main__':
    unittest.main()
