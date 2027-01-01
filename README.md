# Globe News

Independent English world-news website (BBC model, original Globe News style).
Separate from Pak Infos — Pak Infos keeps its own name and site.

- Articles: `content/articles/*.md` (frontmatter: title, category, date, image, description, seo_title, seo_description, keywords, source_name, source_url)
- Posters: `content/uploads/*.jpg` (1200x675, GLOBE NEWS badge, category kicker, headline, date)
- Build: `python3 build.py` -> `dist/` (Cloudflare Pages: build command `python3 build.py`, output `dist`)
- Categories: World, USA, UK, Europe, Asia, Middle East, Business, Technology, Sports, Entertainment, Health, Science
- Domain globenewslive.com connects to the same Pages project later.
