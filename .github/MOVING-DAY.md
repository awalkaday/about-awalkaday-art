# Moving day: book.awalkaday.art becomes the finished book

Planned for just before v1.0.0. Nothing here is done yet. Domain registered at Gandi; DNS at Cloudflare (nothing to change at Gandi).

| Address | December 2026 | After the move |
|---|---|---|
| book.awalkaday.art | GitBook, through Cloudflare's proxy (orange cloud) | this repository, GitHub Pages |
| printlab.awalkaday.art | this repository: CNAME to `awalkaday.github.io`, DNS only (grey cloud) | the workshop, a small repository of its own; the DNS record stays the same |
| draft.awalkaday.art | does not exist | GitBook, the writing desk |

## If book.awalkaday.art stops before that day
In Cloudflare: Rules > Redirect Rules > Create. The `book` record must stay proxied (orange), whatever it points to.
- Request URL `https://book.awalkaday.art/*`
- Target URL `https://printlab.awalkaday.art/${1}`, status **302** (temporary), keep the query string.
Every chapter address is the same on both sites, so old links arrive at the right page. Delete the rule on moving day.

## Before the day
- [ ] GitHub: verify `awalkaday.art` for the organization (organization Settings > Pages > Add a domain), with the TXT record it asks for in Cloudflare. Keep the record. Nobody else can then claim a subdomain while it changes hands. This can be done at any time.
- [ ] The workshop site for printlab is ready in its own repository, without a custom domain yet.
- [ ] A pull request is ready with: `url` in `_config.yml`, `CNAME`, `CITATION.cff`, `indexable: true`, `photographs.json`, the addresses on the covers and in the chapters.
- [ ] Every GitBook page address answers on this site, and so does `/llms-full.txt`.

## The day, in this order
1. **GitBook**, site Settings > Domain and URL: replace `book.awalkaday.art` with `draft.awalkaday.art`. Copy the target it shows.
2. **Cloudflare**: add CNAME `draft` with that target, DNS only. In GitBook, ask search engines not to index the site.
3. **GitHub**, this repository, Settings > Pages > Custom domain: `book.awalkaday.art`, Save. (The `CNAME` file is ignored, because the site is deployed by a workflow.)
4. **Cloudflare**: edit the `book` record: CNAME, target `awalkaday.github.io`, **DNS only (grey)**, so that GitHub can make its certificate. Delete the emergency redirect rule if it exists.
5. Merge the prepared pull request.
6. **GitHub**, the workshop repository, Settings > Pages > Custom domain: `printlab.awalkaday.art`, Save.
7. When GitHub offers it, tick **Enforce HTTPS** on both sites. It usually takes minutes; it can take up to 24 hours.

## Afterwards
- [ ] All pages of `book`, `/pdf/` and `/llms-full.txt` answer; `printlab` and `draft` answer.
- [ ] Submit `https://book.awalkaday.art/sitemap.xml` in Search Console.
- [ ] Tag v1.0.0.

To go back: in GitHub, remove the custom domain; in Cloudflare, give `book` its old GitBook target again (note it before step 4); in GitBook, put the old domain back.
