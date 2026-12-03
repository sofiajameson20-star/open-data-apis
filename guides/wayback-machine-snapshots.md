---
title: "How to list every Wayback Machine snapshot of a website (and export it to CSV)"
description: "List every Wayback Machine snapshot of a URL or domain and export it to CSV, using the official Internet Archive CDX API, with Python examples."
---

# How to list every Wayback Machine snapshot of a website

The Wayback Machine at web.archive.org has captured billions of pages since 1996. Its calendar view is great for browsing, but if you need **every capture of a page or domain as a list**, for SEO audits, domain due diligence, legal evidence or research, you need the data in a spreadsheet.

## Option 1: the CDX API by hand

The Internet Archive's CDX server returns captures as text:

```
https://web.archive.org/cdx/search/cdx?url=example.com&output=json&collapse=timestamp:6
```

`collapse=timestamp:6` keeps one capture per month. Add `matchType=domain` for subdomains, `filter=statuscode:200` for successful captures and paging for big sites. Fine for one URL; tedious for many.

## Option 2: Wayback Machine Scraper (one click)

[Wayback Machine Scraper](https://apify.com/andreaajohansen/internet-archive-wayback) takes a list of URLs or domains and returns one row per snapshot, with capture time, original URL, status code, MIME type, size, digest and ready-to-open snapshot link. It can also give a one-row summary per URL with first and latest capture.

Real rows for `apify.com`, one capture per month (30 November 2026):

| capturedAt | originalUrl | status | snapshotUrl |
|---|---|---|---|
| 2007-05-31 | http://www.apify.com/ | 200 | https://web.archive.org/web/20070531101538/http://www.apify.com:80/ |
| 2011-02-10 | http://apify.com/ | 200 | https://web.archive.org/web/20110210025321/http://apify.com/ |

### Steps

1. Open the Actor and press **Try for free**: monthly snapshots of apify.com in two seconds.
2. Add your own URLs or domains; pick exact page, prefix, host or domain matching, a date range and a collapse period.
3. Export to CSV or Excel, or switch to **summary** to check hundreds of domains' first archive date at once.

Cost: $0.01 per run plus $1 per 1,000 rows.

## Use cases

- **Expired domains**: see what a domain hosted before you buy it.
- **Competitor research**: track how a pricing page changed over the years.
- **Evidence**: find dated captures of what a page said.

Please use the Internet Archive politely, and consider donating at archive.org/donate.

- dev.to: [How to list every Wayback Machine snapshot of a website (and export it to CSV)](https://dev.to/sofiajameson20star/how-to-list-every-wayback-machine-snapshot-of-a-website-and-export-it-to-csv-401i)

## Run it from Python

A ready-to-run example is in [notebooks/internet_archive_wayback.py](../notebooks/internet_archive_wayback.py). It reads your token from the `APIFY_TOKEN` environment variable.

## More guides

- [EUR-Lex Scraper – EU Legislation API](eu-legislation-json.md)
- [Norway Restaurant Inspection Scraper](norway-restaurant-inspections.md)
- [Norway Fish Farm & Aquaculture License Scraper](norway-fish-farms.md)
- [New Business Filings Scraper – Daily New LLC Leads](new-llc-leads.md)
- [Firefox Extensions Scraper – AMO Users, Ratings & Reviews](firefox-extension-stats.md)

[All open data APIs](../)
