# Hermes Agent setup (Week 12)

- Platform: Hermes Agent (Nous Research)
- LLM: OpenRouter, nvidia/nemotron-3-ultra-550b-a55b:free
- Terminal backend: Docker sandbox (nousresearch/hermes-sandbox)
- Channel: Telegram bot, restricted with TELEGRAM_ALLOWED_USERS (only my user ID)
- Secrets: kept in ~/.hermes/.env on my machine, never in this repo
- Jobs: see ../briefing.md and ../digest.md
- Note: OpenRouter's free daily limit ran out during Task 4, so I switched the agent to Google Gemini (gemini-3.5-flash-lite, free tier).
