# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite budget, context rot, just-in-time vs up-front retrieval, compaction, note-taking, sub-agents. Use for: anything on what an agent keeps in context and how it manages long tasks.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it fills across turns, context rot, compaction and context editing. Use for: exact mechanics and token accounting.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A file-directory memory the model reads and writes via tool calls, run by your program. Use for: memory between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, reranking, and when to skip retrieval (knowledge base under 200,000 tokens). Use for: finding the right page in a long manual.

## Wisdom (Communities)

- None chosen yet. Gap: a moderated community for people building small agent projects.

## Gaps

- A beginner-friendly community to test agent-design skills.
