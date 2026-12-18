# Swiss Sales

Swiss Sales is a growth partner for established companies generating at least $5 million in annual revenue. Its positioning is “Your AI-Powered Chief Growth Officer”: find overlooked sales opportunities, work out their value, help put the best ideas into action, and measure the results. AI search is one possible source of growth alongside returning customers, follow-up, offers, and partnerships.

## Site structure

- `index.html`: homepage, Swiss Growth Method, results summary, FAQs, and inquiry form.
- `assets/premium.css`: shared graphite and platinum colors, typography, spacing, and responsive layout.
- `assets/`: vector crests and wordmarks, favicons, and social preview.
- `about/`, `method/`, and `growth-partnership/`: primary partnership pages.
- `case-studies/` and `insights/`: supporting results and practical guides.
- `CNAME`, `robots.txt`, and `sitemap.xml`: hosting and discoverability configuration.

Company copy uses we, us, and our. The crest motto is DOMINUS PROVIDEBIT. The homepage places Proverbs 14:23 (NASB) beneath the Swiss Growth Method. Historical case-study figures remain dated and identified as reported attribution estimates.

## Publishing

The website is hosted on GitHub Pages and publishes from the `main` branch root. Custom domain: `swisssales.com`. Do not change `worldwatch.swisssales.com` records.

## Contact form

The homepage inquiry form submits to the FormSubmit endpoint configured in `index.html`. It collects name, business email, company, annual revenue, and the inquiry, with optional website and phone fields. Annual revenue is required and its ranges begin at $5 million. A honeypot and FormSubmit CAPTCHA are configured. The modal supports keyboard navigation and returns focus to its opener when closed.
