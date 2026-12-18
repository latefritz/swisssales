# Swiss Sales

Swiss Sales is a growth partner for established companies generating at least $5 million in annual revenue. Its positioning is “Your AI-Powered Chief Growth Officer”: find overlooked sales opportunities, work out their value, help put the best ideas into action, and measure the results. AI search is one possible source of growth alongside returning customers, follow-up, offers, and partnerships.

## Site structure

- `index.html`: homepage, Swiss Growth Method, results summary, FAQs, and inquiry form.
- `assets/premium.css`: shared graphite and platinum colors, typography, spacing, and responsive layout.
- `assets/`: vector crests and wordmarks, favicons, and social preview.
- `about/`, `method/`, and `growth-partnership/`: primary partnership pages.
- `case-studies/` and `insights/`: supporting results and practical guides.
- `CNAME`, `robots.txt`, and `sitemap.xml`: hosting and discoverability configuration.

Company copy uses we, us, and our. Body copy should use connected, natural sentences and concrete examples. Avoid strings of clipped fragments or corporate phrases such as "the distribution partner nobody's called." Explain partnerships in terms of existing relationships with businesses that could sell the company's products or subscriptions. The crest motto is DOMINUS PROVIDEBIT. The homepage places Proverbs 14:23 (NASB) beneath the Swiss Growth Method. Historical case-study figures remain dated and identified as reported attribution estimates. The PackagingSupplies.com case study credits Swiss Sales with identifying the opportunity, developing the strategy, and implementing the AI search channel. Copy must make that implementation role clear. Public pricing is an annual partnership with a monthly retainer starting at $10,000 plus a commission on agreed new sales. The retainer is positioned around the opportunity and the sales growth sought. No commission percentage or private client compensation is published.

## Publishing

The website is hosted on GitHub Pages and publishes from the `main` branch root. Custom domain: `swisssales.com`. Do not change `worldwatch.swisssales.com` records.

## Responsive presentation

Keep text inside its available column without hiding page overflow. Centered hero content needs explicit width limits, and long headings must have a safe wrapping fallback. Interior `.shell.main` containers retain 36px side gutters on desktop and 22px on phones; do not let a vertical-spacing shorthand reset those gutters. Editorial two-column sections stack at 900px. Small-phone hero headings have a separate scale below 480px. Keep controls and links free of decorative arrow glyphs; use their wording, borders, and hover states to communicate the action. Preserve browser zoom and the SVG logo artwork. The phone menu includes the conversation link, and the inquiry form keeps its close button visible while its fields scroll.

The Switzerland introduction keeps the business application after the country story. Its December 2026 factual basis is the [Federal Statistical Office's population release](https://statistik.admin.ch/en/news/2026-0167), the [Swiss government's economic overview](https://www.aboutswitzerland.eda.admin.ch/en/swiss-economy-overview), its [export overview](https://www.aboutswitzerland.eda.admin.ch/en/swiss-economy-overview-export), and [WIPO's 2026 Global Innovation Index](https://www.wipo.int/en/web/global-innovation-index/w/news/2026/highlights-from-the-launch-of-the-global-innovation-index-2026). The population is rounded; the innovation claim is explicitly dated.

## Contact form

The homepage inquiry form submits to the FormSubmit endpoint configured in `index.html`. It collects name, business email, company, annual revenue, and the inquiry, with optional website and phone fields. Annual revenue is required and its ranges begin at $5 million. A honeypot and FormSubmit CAPTCHA are configured. The modal supports keyboard navigation and returns focus to its opener when closed.
