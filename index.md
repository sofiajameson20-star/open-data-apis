---
title: Open Data APIs by GTMFM Data
description: Clean JSON and CSV from official public data sources – EU legislation, Norwegian restaurant inspections and fish farms, new US LLCs, Wayback Machine snapshots and Firefox add-ons – with guides and Python examples.
---

# Open Data APIs by GTMFM Data

Ready-made APIs for **official public data** that is hard to download in bulk. Every tool reads the source's own open-data API or file (no logins, no personal data beyond public business information), returns clean JSON, CSV or Excel, and costs a few cents to try on [Apify](https://apify.com/andreaajohansen). Pay per result, no subscription.

| Tool | What you get | Price | Docs |
|---|---|---|---|
| [EUR-Lex Scraper – EU Legislation API](https://apify.com/andreaajohansen/eur-lex-cellar) | EU regulations and directives with CELEX, dates, in-force status, EuroVoc, PDF links and optional full text | $1 / 1,000 acts + $0.01/run | [Guide](guides/eu-legislation-json.md) · [Python](notebooks/eur_lex_cellar.py) |
| [Norway Restaurant Inspection Scraper](https://apify.com/andreaajohansen/norway-restaurant-hygiene) | Official food-safety (smilefjes) results for every restaurant in Norway | $2 / 1,000 rows + $0.01/run | [Guide](guides/norway-restaurant-inspections.md) · [Python](notebooks/norway_restaurant_hygiene.py) |
| [Norway Fish Farm & Aquaculture License Scraper](https://apify.com/andreaajohansen/norway-aquaculture-register) | Salmon and fish farm licences and sites from Fiskeridirektoratet, with GPS | $2 / 1,000 rows + $0.01/run | [Guide](guides/norway-fish-farms.md) · [Python](notebooks/norway_aquaculture_register.py) |
| [New Business Filings Scraper – Daily New LLC Leads](https://apify.com/andreaajohansen/us-new-business-filings) | Newly registered LLCs and corporations every day (NY, CO, CT, OR) | $1 / 1,000 companies + $0.01/run | [Guide](guides/new-llc-leads.md) · [Python](notebooks/us_new_business_filings.py) |
| [Wayback Machine Scraper – Snapshots & Archive.org Search](https://apify.com/andreaajohansen/internet-archive-wayback) | Every Wayback Machine capture of a page or domain, plus archive.org search | $1 / 1,000 rows + $0.01/run | [Guide](guides/wayback-machine-snapshots.md) · [Python](notebooks/internet_archive_wayback.py) · [dev.to article](https://dev.to/sofiajameson20star/how-to-list-every-wayback-machine-snapshot-of-a-website-and-export-it-to-csv-2c5n) |
| [Firefox Extensions Scraper – AMO Users, Ratings & Reviews](https://apify.com/andreaajohansen/firefox-addons-amo) | Firefox add-on users, ratings, reviews, versions and permissions | $1 / 1,000 add-ons + $0.01/run | [Guide](guides/firefox-extension-stats.md) · [Python](notebooks/firefox_addons_amo.py) |

## Guides

Step-by-step guides with real sample output are in [guides](guides/README.md). Python examples using `apify-client` are in [notebooks](notebooks/README.md).

## Free sample datasets

Free 500-row samples on Hugging Face:

- [EU legislation (EUR-Lex) sample](https://huggingface.co/datasets/gtmfm-data/eu-legislation-eurlex-sample)
- [Norway aquaculture licences sample](https://huggingface.co/datasets/gtmfm-data/norway-aquaculture-licences-sample) (also on [Kaggle](https://www.kaggle.com/datasets/gtmfmdata/norway-aquaculture-licences-500-row-sample))
- [Norway restaurant inspections sample](https://huggingface.co/datasets/gtmfm-data/norway-restaurant-inspections-sample)

## Articles

- dev.to: [GTMFM Data on dev.to](https://dev.to/sofiajameson20star)
- dev.to: [New LLCs in Python: pull last week's business filings from 4 state open-data APIs](https://dev.to/sofiajameson20star/new-llcs-in-python-pull-last-weeks-business-filings-from-4-state-open-data-apis-4dpm)
- Postman: [Open Data APIs public workspace](https://www.postman.com/gtmfmdata/open-data-apis-eur-lex-wayback-us-filings-norway-registers)
- awesome-legal-data: [EUR-Lex Scraper listing (pull request)](https://github.com/openlegaldata/awesome-legal-data/pull/88)
- Hashnode: [GTMFM Data on Hashnode](https://gtmfmdata.hashnode.dev), including [How to download all EU legislation as JSON](https://gtmfmdata.hashnode.dev/how-to-download-all-eu-legislation-as-json-regulations-directives-decisions)
- Medium: [How to get Norwegian restaurant inspection results as CSV or JSON](https://medium.com/@gddcy6fs/how-to-get-norwegian-restaurant-inspection-results-mattilsynet-smilefjes-as-csv-or-json-377cf20b6b97)

## Licence and credits

Code in this repository (the Python examples) is released under the [MIT licence](LICENSE). Data belongs to its publishers and keeps their licences: EUR-Lex / Publications Office of the EU (Decision 2011/833/EU), Mattilsynet (CC BY 4.0), Fiskeridirektoratet (NLOD 2.0), US state open-data portals, the Internet Archive and Mozilla AMO. Not affiliated with any of these organisations.

Questions or requests: open an issue in this repository or on the Actor's Issues tab on Apify.
