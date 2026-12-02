# Agent Architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, compaction, tool-result clearing, note-taking, just-in-time retrieval. Use for: deciding what an agent keeps in context.
- [Docs: Conversation state (OpenAI)](https://developers.openai.com/api/docs/guides/conversation-state)
  Calls are stateless by default; history is resent and billed as input; context window covers input and output. Use for: cost and what persists between calls.
- [Article: Contextual Retrieval (Anthropic)](https://anthropic.com/news/contextual-retrieval)
  Chunking, embeddings versus keyword (BM25) search, when to include the whole knowledge base. Use for: finding pages in long manuals.
- [Docs: Prompt caching (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Prefix matching, cache prices and lifetime. Use for: cost of resent context.
- [Help: What are tokens and how to count them (OpenAI)](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
  Rough token-to-word rule. Use for: size estimates. Seen in search results.

## Wisdom (Communities)

- [Hugging Face Forums, Beginners](https://discuss.huggingface.co/c/beginners/5)
  Searchable beginner Q&A. Use for: sanity-checking a design before a review.
