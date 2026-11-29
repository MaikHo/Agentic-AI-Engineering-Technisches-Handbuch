"""Didaktisches lexikalisches Retrieval, keine Embedding-Suche."""
import re
from collections import Counter

def tokens(text):
    return Counter(re.findall(r"\w+", text.lower()))

def search(query, documents, k=3):
    q = tokens(query)
    scored = [(sum((q & tokens(text)).values()), key) for key, text in documents.items()]
    return [key for score, key in sorted(scored, key=lambda x: (-x[0], x[1]))[:k] if score > 0]

if __name__ == "__main__":
    docs = {"a": "Agenten nutzen Werkzeuge", "b": "RAG findet Dokumente", "c": "Tests prüfen Verhalten"}
    assert search("RAG Dokumente", docs) == ["b"]
    assert search("unbekannt", docs) == []
    print("Retrieval smoke tests passed")
