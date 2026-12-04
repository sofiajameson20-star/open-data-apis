---
title: "How to get Firefox extension user counts, ratings and reviews (AMO API guide)"
description: "Get Firefox extension daily users, ratings, reviews, versions and permissions from addons.mozilla.org (AMO API), with Python examples."
---

# How to get Firefox extension user counts, ratings and reviews

> Also published on dev.to: [How to get Firefox extension user counts, ratings and reviews (AMO API guide)](https://dev.to/sofiajameson20star/how-to-get-firefox-extension-user-counts-ratings-and-reviews-amo-api-guide-1379)

Whether you build browser extensions, invest in them or audit their permissions, you often need numbers: **how many daily users does an extension have, how is it rated, when was it last updated, and what permissions does it ask for?** For Firefox, all of this is public on addons.mozilla.org (AMO).

## Option 1: the AMO API v5

Mozilla documents a public API (mozilla.github.io/addons-server). For example:

```
https://addons.mozilla.org/api/v5/addons/search/?q=password%20manager&type=extension&sort=users
```

Responses are paged JSON with nested, localised fields. Reviews, versions and permissions need extra calls per add-on.

## Option 2: Firefox Extensions Scraper (flat rows, one click)

[Firefox Extensions Scraper](https://apify.com/andreaajohansen/firefox-addons-amo) calls the same official API and returns one flat row per add-on: daily users, weekly downloads, rating, ratings count, version, release date, permissions, developer, categories and optional reviews.

Real rows for "password manager" (30 November 2026):

| name | averageDailyUsers | rating | ratings |
|---|---|---|---|
| Bitwarden Password Manager | 1,043,316 | 4.58 | 9,405 |

### Steps

1. Open the Actor and press **Try for free**: the top 20 password-manager extensions in seconds.
2. Enter your keywords, slugs or AMO URLs, or browse a category sorted by users or rating.
3. Turn on **Include reviews** if you need them; export to CSV, Excel or JSON.
4. Schedule it daily to track user growth over time.

Cost: $0.01 per run plus $1 per 1,000 add-ons, reviews included.

## Ideas

- Track your extension against competitors every week.
- Find extensions with many users but no update in two years (acquisition or replacement opportunities).
- Audit which popular extensions request `<all_urls>` access.

## Run it from Python

A ready-to-run example is in [notebooks/firefox_addons_amo.py](../notebooks/firefox_addons_amo.py). It reads your token from the `APIFY_TOKEN` environment variable.

## More guides

- [EUR-Lex Scraper – EU Legislation API](eu-legislation-json.md)
- [Norway Restaurant Inspection Scraper](norway-restaurant-inspections.md)
- [Norway Fish Farm & Aquaculture License Scraper](norway-fish-farms.md)
- [New Business Filings Scraper – Daily New LLC Leads](new-llc-leads.md)
- [Wayback Machine Scraper – Snapshots & Archive.org Search](wayback-machine-snapshots.md)

[All open data APIs](../)
