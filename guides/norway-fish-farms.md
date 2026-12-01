---
title: "How to get a list of every fish farm and salmon licence in Norway"
description: "List every Norwegian fish farm and salmon aquaculture licence from Fiskeridirektoratet (Akvakulturregisteret): companies, species, capacity, locations."
---

# How to get a list of every fish farm and salmon licence in Norway

> Also published on dev.to: [How to get a list of every fish farm and salmon licence in Norway](https://dev.to/sofiajameson20star/how-to-get-a-list-of-every-fish-farm-and-salmon-licence-in-norway-13gf)


Norway is the world's largest producer of farmed Atlantic salmon, and every farm needs a licence in **Akvakulturregisteret**, the public aquaculture register run by **Fiskeridirektoratet** (the Directorate of Fisheries). That makes it the authoritative list of who farms what, where, and at what capacity.

## What you can get

- **Licences**: licence number, company and organisation number, purpose (commercial, R&D, broodstock...), species, production stage, permitted capacity, municipality, county, production area, grant and validity dates, status.
- **Sites**: site number and name, location, water type, placement and **GPS coordinates**, with the licences linked to each site.
- Species include Atlantic salmon, rainbow trout, cod, halibut, mussels, oysters, scallops and seaweed.

## Option 1: Fiskeridirektoratet's map and search

The directorate has a web search and map. Good for looking up one company; slow for exporting thousands of rows.

## Option 2: the official API, cleaned up

[Norway Fish Farm & Aquaculture License Scraper](https://apify.com/andreaajohansen/norway-aquaculture-register) reads the directorate's public API and gives you clean rows as JSON, CSV or Excel.

Real rows from a run on 30 November 2026:

| licenseNumber | organisationName | species | municipality |
|---|---|---|---|
| A-A-0001 | NMBU | Atlantic salmon, Sea trout, Rainbow trout | Ås |
| A-AS-0004 | Miljøstiftelsen Bellona | Sea belt, Sea lettuce | Asker |

### Steps

1. Open the Actor and press **Try for free** (25 active licences in seconds).
2. Choose **licences** or **sites** and filter by county, municipality, species, organisation number or status.
3. Export, or schedule weekly to catch new and changed licences.

Cost: $0.01 per run plus $2 per 1,000 rows.

## Who uses this

Seafood analysts and investors, suppliers to fish farms (feed, nets, boats, sensors, health services), insurers, consultants and researchers mapping production by region.

## Run it from Python

A ready-to-run example is in [notebooks/norway_aquaculture_register.py](../notebooks/norway_aquaculture_register.py). It reads your token from the `APIFY_TOKEN` environment variable.

## More guides

- [EUR-Lex Scraper – EU Legislation API](eu-legislation-json.md)
- [Norway Restaurant Inspection Scraper](norway-restaurant-inspections.md)
- [New Business Filings Scraper – Daily New LLC Leads](new-llc-leads.md)
- [Wayback Machine Scraper – Snapshots & Archive.org Search](wayback-machine-snapshots.md)
- [Firefox Extensions Scraper – AMO Users, Ratings & Reviews](firefox-extension-stats.md)

[All open data APIs](../)
