# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking, sub-agents. Use for: anything about what an agent keeps in context and how it remembers.
- [Docs: Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it grows each turn, context rot, compaction. Use for: the mechanics and limits of the window.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A file-based memory the application implements; the agent reads and writes it across sessions. Use for: designing memory between sessions.
- [Course notes: "RAG Pipeline" (Mukul Pareek, Business Analytics)](https://mukulpareek.github.io/24_RAG_Pipeline.html)
  Beginner overview of chunking, embeddings, vector stores, reranking. Personal course notes with no verified affiliation: use for orientation, and verify numbers elsewhere.

## Wisdom (Communities)

- None chosen yet. Gap: a well-moderated community for building agents and retrieval systems.

## Gaps

- A primary, peer-reviewed or official source on retrieval (RAG) for a beginner, to replace the course notes above.
