# Beispiele
- AgentLoop: .NET-8-Konsolenprojekt mit Fake-Modell und expliziter Tool-Policy.
- retrieval.py: Python 3, Standardbibliothek; lexikalische Suche als Baseline.
- ollama-chat.sh: POSIX-Shell mit curl und jq; Modell muss lokal installiert sein. Aufruf: MODEL=modellname sh ollama-chat.sh.
- tool-schema.json: generisches Tool-Schema, das an den jeweiligen Provider angepasst werden muss.

Python ist lokal geprüft; .NET, Modellserver und Shell-Netzwerkaufruf sind nicht end-to-end getestet.

- `vector_search.py`: Exakte Kosinus-Suche mit künstlichen Vektoren, Zugriffsfilter vor Ranking und drei Unit-Tests.
- `approval.py`: Bindung einer Freigabe an Aktion, Ressource, Task und Nutzlast; prüft auch Ablauf und aktuelle Berechtigungen. Kein produktiver Autorisierungsdienst.
