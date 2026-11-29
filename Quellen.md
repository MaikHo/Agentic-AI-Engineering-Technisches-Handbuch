# Quellen und Vertiefung

Stand: 29.11.2026. Die Kapitel sind eigenständig formuliert. Herstellerseiten zu Claude Code, OpenCode, Qwen Code Skills, MCP, Agent Skills, LM Studio, Ollama, Microsoft Agent Framework, OWASP und Qdrant wurden stichprobenartig recherchiert. Weitere Links sind Literaturhinweise ohne vollständige Einzelprüfung.

- https://agentskills.io/specification
- https://arxiv.org/abs/1706.03762
- https://arxiv.org/abs/2005.11401
- https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more
- https://code.claude.com/docs/en/how-claude-code-works
- https://docs.ollama.com/api/introduction
- https://genai.owasp.org/llm-top-10/
- https://git-scm.com/docs
- https://github.com/modelcontextprotocol/csharp-sdk
- https://github.com/openai/codex
- https://learn.microsoft.com/agent-framework/overview
- https://learn.microsoft.com/dotnet/core/testing/
- https://lmstudio.ai/docs/developer
- https://modelcontextprotocol.io/docs/learn/architecture
- https://opencode.ai/docs/agents/
- https://opentelemetry.io/docs/
- https://qdrant.tech/documentation/embeddings/ollama/
- https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/
## Zusätzlich geprüfte technische Referenzen

- https://huggingface.co/docs/transformers/main/cache_explanation – KV-Cache und Attention (Kapitel 1, 11).
- https://huggingface.co/docs/transformers/main/kv_cache – Varianten und Speichertrade-offs.
- https://www.anthropic.com/research/building-effective-agents – Unterscheidung von Workflows und Agenten (Kapitel 4, 7).
- https://blog.modelcontextprotocol.io/posts/2026-07-28/ – Änderungen der Protokollrevision 2026-07-28 (Kapitel 6).
- https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-11-25/basic/lifecycle.mdx – früherer Initialisierungs-Lifecycle, nicht mit 2026-07-28 vermischen.
- https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/ – Host-spezifische Skill-Unterstützung (Kapitel 2, 5).

Die Erklärungen, Rechenbeispiele und Übungen sind eigenständige didaktische Darstellungen, keine vollständigen Übersetzungen der Quellen.


## Ergänzungen und erneute Stichproben zur Ausgabe 2.0

Am 29.11.2026 wurden folgende Dokumentationsseiten bzw. ihre Suchauszüge zur Überprüfung konkreter Versions- und Sicherheitsfragen herangezogen. Nicht sämtliche Seiten wurden vollständig gelesen. Die Beispiele und Fallanalysen sind eigenständige didaktische Ausarbeitungen.

| Kapitel | Referenz | Schwerpunkt |
|---|---|---|
| 2, 3 | https://code.claude.com/docs/en/how-claude-code-works | Agent-Host, Checkpoints und Berechtigungen |
| 2 | https://opencode.ai/docs/providers/ | Provider-Anbindung |
| 2, 4 | https://opencode.ai/docs/agents/ | Agentenkonfiguration und Subagenten |
| 2, 10 | https://opencode.ai/docs/permissions/ | V1-/V2-Syntax und effektive Rechte |
| 2, 5 | https://qwenlm.github.io/qwen-code-docs/en/users/features/approval-mode/ | Freigabemodi |
| 2, 5 | https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/ | Skill-Registrierung |
| 3 | https://qwenlm.github.io/qwen-code-docs/en/users/features/rules/ | Regeln und Kontextdateien |
| 5 | https://qwenlm.github.io/qwen-code-docs/en/users/features/commands/ | Commands und Erweiterungen |
| 1, 11 | https://huggingface.co/docs/transformers/en/kv_cache | Cache-Varianten |
| 6 | https://blog.modelcontextprotocol.io/posts/2026-07-28/ | Protokollrevision 2026-07-28 |
| 6 | https://csharp.sdk.modelcontextprotocol.io/v2/concepts/stateless/stateless.html | C#-SDK, zustandslose Revision |
| 3, 10 | https://genai.owasp.org/llm2026/llm012026-prompt-injection/ | Prompt Injection |
| 6, 10 | https://genai.owasp.org/llm2026/llm032026-excessive-agency/ | Übermäßige Aktionsrechte |
| 10 | https://genai.owasp.org/top-10-for-llm-applications-2026/ | Sicherheitsrisiken |

### Weitere fachliche Literaturhinweise (nicht erneut vollständig geprüft)

- https://huggingface.co/docs/transformers/main/tokenizer_summary – Tokenisierung.
- https://huggingface.co/docs/transformers/main/quantization/overview – Quantisierung.
- https://arxiv.org/abs/1603.09320 – HNSW.
- https://doi.org/10.1561/1500000019 – BM25.
- https://doi.org/10.1145/1571941.1572114 – Reciprocal Rank Fusion.
- https://eur-lex.europa.eu/eli/reg/2016/679/oj – DSGVO (keine rechtliche Einzelfallbewertung).

Bei Implementierungen stets die Dokumentation der konkret installierten Version verwenden. Kein vollständiger Herstellervergleich sämtlicher optionaler Features und keine Preis- oder Lizenzfreigabe für einzelne Produkte.
