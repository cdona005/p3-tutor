# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, compaction, note-taking, just-in-time retrieval. Use for: O3 (primary source).
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow, caching. Use for: limits and cost.
- [Claude docs: Working with messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default; the full history is sent each time. Use for: what is kept between steps.
- [Claude docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Files kept between sessions, in storage your application controls. Use for: memory design.
- [Claude docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens, context window, RAG. Use for: definitions.

## Wisdom (Communities)

- [Hugging Face forums, course category](https://discuss.huggingface.co/c/course/20)
  Includes Agents Course threads. Use for: asking about agent designs.
