"""Reproduzierbare Experimente ohne externe Bibliotheken."""
import math
import unittest


def softmax(logits, temperature=1.0):
    if not logits or temperature <= 0:
        raise ValueError('Nichtleere Logits und positive Temperatur erforderlich')
    scaled = [x / temperature for x in logits]
    maximum = max(scaled)
    values = [math.exp(x - maximum) for x in scaled]
    return [x / sum(values) for x in values]


def kv_bytes(layers, kv_heads, head_dim, tokens, element_bytes=2):
    return 2 * layers * kv_heads * head_dim * tokens * element_bytes


def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:
        if len(set(ranking)) != len(ranking):
            raise ValueError('Doppelte IDs in Rangliste')
        for rank, doc in enumerate(ranking, 1):
            scores[doc] = scores.get(doc, 0) + 1 / (k + rank)
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


class GrundlagenTests(unittest.TestCase):
    def test_softmax(self):
        probabilities = softmax([2, 1, 0])
        self.assertAlmostEqual(sum(probabilities), 1)
        self.assertAlmostEqual(probabilities[0], .6652409558)
        self.assertGreater(softmax([2, 1, 0], .5)[0], probabilities[0])

    def test_stability(self):
        self.assertAlmostEqual(sum(softmax([10000, 10001])), 1)

    def test_cache(self):
        self.assertEqual(kv_bytes(32, 8, 128, 32768), 4 * 1024**3)

    def test_rrf(self):
        self.assertEqual(rrf([['a', 'b'], ['c', 'a']])[0][0], 'a')


if __name__ == '__main__':
    unittest.main()
