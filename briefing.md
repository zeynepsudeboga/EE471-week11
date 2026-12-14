# Morning Briefing Job (Hermes Agent)

## Job settings
- Name: morning-briefing
- Job ID: 4f286b27670c
- Schedule: `0 8 * * 1-5` (weekdays at 08:00)
- Timezone: Europe/Istanbul
- Delivery: Telegram (my bot, home chat)
- Manual trigger: `hermes cron run morning-briefing`

## Prompt
You are preparing a morning briefing for an electronics engineering student interested in AI. Search the web for news on 'AI agents and open-source LLMs' published in the last 24 hours. Pick the top 3 stories, each from a different source. For each story write: a bold title, a 2-sentence summary, and the link. Use a short, neutral, informative tone. Start with the heading 'Morning AI Briefing' and today's date, and end with one sentence on the overall trend.

## Prompt tuning
In the manual test all 3 stories came from the same site, so I added "each from a different source".
