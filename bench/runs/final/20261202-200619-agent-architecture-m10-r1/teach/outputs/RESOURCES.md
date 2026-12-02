# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited budget, context rot, compaction, note-taking, just-in-time retrieval. Use for: O3.
- [Context windows (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens when it is exceeded. Use for: limits and cost.
- [Using the Messages API (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default; the full history is sent each request. Use for: state between steps.
- [Memory overview (LangChain docs)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (thread) versus long-term (cross-session) memory. Use for: designing what to save.
- [Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Chunking and search over large document sets; when to just include everything. Use for: long manuals.

## Wisdom (Communities)

None verified yet.

## Gaps

- A community where agent designs get critiqued: the one link found was a forum-feedback category, so it was dropped.
