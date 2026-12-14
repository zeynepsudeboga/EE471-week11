# Daily Tech Digest Job (Hermes Agent)

## Job settings
- Name: tech-digest
- Job ID: 7b3e1ec3e8fe
- Schedule: `0 20 * * *` (every day at 20:00)
- Timezone: Europe/Istanbul
- Delivery: Telegram (my bot, home chat)
- Manual trigger: `hermes cron run tech-digest`

## Final prompt
Curate a daily tech digest for an electronics engineering student. Interests: wireless and IoT communication protocols (BLE, MQTT, CoAP), embedded systems and microcontrollers, machine learning and AI agents. Sources: Hacker News front page, GitHub Trending, arXiv cs.AI and cs.NI new submissions, and Hackaday. Only use items from the last 24 hours. Skip duplicates, press releases, generic AI hype and thin listicles. Also skip consumer apps, hacking or piracy stories, and desktop or laptop hardware news. Put an item under Embedded only if it is about microcontrollers, firmware or embedded hardware. Return 5 to 8 items grouped by category (Protocols & Networking, Embedded, AI/ML). For each item give: title, link, a one-sentence summary, one sentence on why it matters to me, and its source name. Use only the item's real URL, do not invent other links. Start directly with the heading 'Daily Tech Digest' and the date, with no preamble. Keep the tone concise and technical.

## What I changed after the first run
The first digest included off-topic items (a police-car detector app, an HDCP hacking story, Linux on M4 Macs under "Embedded") and invented links, so I added skip rules for consumer apps, hacking and laptop hardware news, a stricter Embedded definition, and a "real URLs only, no preamble" rule.
