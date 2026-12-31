---
title: Open Data APIs by GTMFM Data
description: Clean JSON and CSV from official public data sources – EU legislation, Norwegian restaurant inspections and fish farms, new US LLCs, Wayback Machine snapshots and Firefox add-ons – plus job feeds from Greenhouse, Lever and Ashby and small developer utilities, with guides and Python examples.
---

# Open Data APIs by GTMFM Data

Ready-made APIs for **official public data** that is hard to download in bulk. Every tool reads the source's own open-data API or file (no logins, no personal data beyond public business information), returns clean JSON, CSV or Excel, and costs a few cents to try on [Apify](https://apify.com/andreaajohansen). Pay per result, no subscription.

| Tool | What you get | Price | Docs |
|---|---|---|---|
| [EUR-Lex Scraper – EU Legislation API](https://apify.com/andreaajohansen/eur-lex-cellar) | EU regulations and directives with CELEX, dates, in-force status, EuroVoc, PDF links and optional full text | $1 / 1,000 acts + $0.00005/run | [Guide](guides/eu-legislation-json.md) · [Python](notebooks/eur_lex_cellar.py) |
| [Norway Restaurant Inspection Scraper](https://apify.com/andreaajohansen/norway-restaurant-hygiene) | Official food-safety (smilefjes) results for every restaurant in Norway | $2 / 1,000 rows + $0.00005/run | [Guide](guides/norway-restaurant-inspections.md) · [Python](notebooks/norway_restaurant_hygiene.py) |
| [Norway Fish Farm & Aquaculture License Scraper](https://apify.com/andreaajohansen/norway-aquaculture-register) | Salmon and fish farm licences and sites from Fiskeridirektoratet, with GPS | $2 / 1,000 rows + $0.00005/run | [Guide](guides/norway-fish-farms.md) · [Python](notebooks/norway_aquaculture_register.py) · [Figshare sample (DOI)](https://doi.org/10.6084/m9.figshare.35443873) |
| [New Business Filings Scraper – Daily New LLC Leads](https://apify.com/andreaajohansen/us-new-business-filings) | Newly registered LLCs and corporations every day (NY, CO, CT, OR) | $1 / 1,000 companies + $0.00005/run | [Guide](guides/new-llc-leads.md) · [Python](notebooks/us_new_business_filings.py) |
| [Wayback Machine Scraper – Snapshots & Archive.org Search](https://apify.com/andreaajohansen/internet-archive-wayback) | Every Wayback Machine capture of a page or domain, plus archive.org search | $1 / 1,000 rows + $0.00005/run | [Guide](guides/wayback-machine-snapshots.md) · [Python](notebooks/internet_archive_wayback.py) · [dev.to article](https://dev.to/sofiajameson20star/how-to-list-every-wayback-machine-snapshot-of-a-website-and-export-it-to-csv-2c5n) |
| [Firefox Extensions Scraper – AMO Users, Ratings & Reviews](https://apify.com/andreaajohansen/firefox-addons-amo) | Firefox add-on users, ratings, reviews, versions and permissions | $1 / 1,000 add-ons + $0.00005/run | [Guide](guides/firefox-extension-stats.md) · [Python](notebooks/firefox_addons_amo.py) |

## Job data and developer utilities

Small tools for job data and everyday data tasks. They use official public APIs (job-board APIs, RDAP) or only the files and URLs you give them. No logins.

| Tool | What you get | Price | Docs |
|---|---|---|---|
| [Greenhouse, Lever & Ashby Jobs Scraper – ATS Job Feed API](https://apify.com/andreaajohansen/ats-job-feed) | Open jobs from company career pages on Greenhouse, Lever and Ashby, normalized: title, location, remote, department, salary, dates, apply URL. Filters and a "new jobs only" mode | $1.50 / 1,000 jobs + $0.00005/run | |
| [Remote Jobs Scraper – Remote OK, Jobicy & Company Boards](https://apify.com/andreaajohansen/remote-jobs-aggregator) | Remote jobs from Remote OK, Jobicy and remote-first company boards, deduplicated, with source credits | $1 / 1,000 jobs + $0.00005/run | |
| [Merge, Dedupe & Diff Datasets – CSV, JSON & Apify Data](https://apify.com/andreaajohansen/dataset-merge-dedupe-diff) | Merge files and datasets, remove duplicates by key, or diff two snapshots into added, removed and changed rows | $0.20 / 1,000 output rows + $0.00005/run | |
| [Bulk File & Image Downloader – URL List or Dataset to Storage](https://apify.com/andreaajohansen/bulk-file-downloader) | Download files and images from a URL list or a dataset field, with status, size, SHA-256 and a download link per file | $1 / 1,000 files + $0.00005/run | |
| [PDF to Text Extractor – Bulk PDF Text, Pages & Metadata](https://apify.com/andreaajohansen/pdf-text-extractor) | Text from public PDFs, one row per PDF or per page, with page count and metadata; scanned pages flagged | $1.50 / 1,000 PDFs + $0.00005/run | [dev.to article](https://dev.to/sofiajameson20star/pdf-urls-to-text-in-python-one-row-per-page-ready-for-rag-chunking-53ek) |
| [Bulk Domain Availability Checker – RDAP & WHOIS Data, Expiry](https://apify.com/andreaajohansen/domain-availability-rdap) | Bulk domain availability, expiry date and registrar via public RDAP | $1 / 1,000 domains + $0.00005/run | [dev.to article](https://dev.to/sofiajameson20star/bulk-domain-availability-check-in-python-with-rdap-no-api-key-no-whois-parsing-2m4p) |
| [Bulk URL Status Checker – HTTP Codes, Redirects & Canonical](https://apify.com/andreaajohansen/url-status-redirect-checker) | Bulk HTTP status codes, redirect chains and canonical tags | $0.04 / 1,000 URLs + $0.00005/run | [HackMD guide](https://hackmd.io/Lt-A6BNUQX-fEKCUB0s2yQ) |

## Automation templates

Importable [n8n](https://n8n.io) workflows that keep an Actor running on a schedule are in [templates](templates/README.md):

- [Daily US new business filings to Google Sheets](templates/n8n-daily-us-new-business-filings-to-google-sheets.json) with the [New Business Filings Scraper](https://apify.com/andreaajohansen/us-new-business-filings)
- [New Norway restaurant hygiene results to webhook](templates/n8n-new-restaurant-hygiene-results-to-webhook.json) with the [Norway Restaurant Inspection Scraper](https://apify.com/andreaajohansen/norway-restaurant-hygiene)
- [Daily new remote jobs to webhook](templates/n8n-daily-new-remote-jobs-to-webhook.json) with the [Remote Jobs Scraper](https://apify.com/andreaajohansen/remote-jobs-aggregator)

## Guides

Step-by-step guides with real sample output are in [guides](guides/README.md). Python examples using `apify-client` are in [notebooks](notebooks/README.md).

## Free sample datasets

Free 500-row samples on Hugging Face:

- [EU legislation (EUR-Lex) sample](https://huggingface.co/datasets/gtmfm-data/eu-legislation-eurlex-sample) (also on [Zenodo](https://zenodo.org/records/25116289))
- [Norway aquaculture licences sample](https://huggingface.co/datasets/gtmfm-data/norway-aquaculture-licences-sample) (also on [Kaggle](https://www.kaggle.com/datasets/gtmfmdata/norway-aquaculture-licences-500-row-sample))
- [Norway restaurant inspections sample](https://huggingface.co/datasets/gtmfm-data/norway-restaurant-inspections-sample)

## Articles

- dev.to: [GTMFM Data on dev.to](https://dev.to/sofiajameson20star)
- [Pulling Public ATS Job Boards (Greenhouse, Lever, Ashby) as Clean JSON in Python](https://telegra.ph/Pulling-Public-ATS-Job-Boards-Greenhouse-Lever-Ashby-as-Clean-JSON-in-Python-12-23)
- [Bulk PDF Text Extraction: A Quality Checklist for RAG and Search Pipelines](https://rentry.co/yvcg697n)
- Mataroa: [Building a Free Remote-Jobs Feed from Public JSON APIs (Python Normalization & Deduplication)](https://gtmfmdata.mataroa.blog/blog/building-a-free-remote-jobs-feed-from-public-json-apis-python-normalization-deduplication/)
- JustPaste.it: [How to Merge, Deduplicate, and Diff Large CSV/JSON Datasets in Python](https://justpaste.it/jrh9e)
- aNotepad: [Bulk Downloading Files from a CSV or JSON URL List in Python (Retries, SHA-256 Checksums, and Content-Type Validation)](https://anotepad.com/note/read/33dit44d)
- dpaste: [Norwegian Restaurant Inspection Results (Mattilsynet Smilefjes) as CSV or JSON with Python](https://dpaste.com/3HJSTZ8U7)
- awesome-nocode-lowcode: [EUR-Lex Scraper listing (pull request)](https://github.com/kairichard/awesome-nocode-lowcode/pull/485)
- dev.to: [New LLCs in Python: pull last week's business filings from 4 state open-data APIs](https://dev.to/sofiajameson20star/new-llcs-in-python-pull-last-weeks-business-filings-from-4-state-open-data-apis-4dpm)
- dev.to: [PDF URLs to text in Python: one row per page, ready for RAG chunking](https://dev.to/sofiajameson20star/pdf-urls-to-text-in-python-one-row-per-page-ready-for-rag-chunking-53ek)
- dev.to: [Bulk domain availability check in Python with RDAP (no API key, no WHOIS parsing)](https://dev.to/sofiajameson20star/bulk-domain-availability-check-in-python-with-rdap-no-api-key-no-whois-parsing-2m4p)
- HackMD: [Bulk URL Status & Redirect Chain Checker (HTTP Status, 301/302 Chains, 404s)](https://hackmd.io/Lt-A6BNUQX-fEKCUB0s2yQ)
- Postman: [Open Data APIs public workspace](https://www.postman.com/gtmfmdata/open-data-apis-eur-lex-wayback-us-filings-norway-registers)
- awesome-legal-data: [EUR-Lex Scraper listing (pull request)](https://github.com/openlegaldata/awesome-legal-data/pull/88)
- Hashnode: [GTMFM Data on Hashnode](https://gtmfmdata.hashnode.dev), including [How to download all EU legislation as JSON](https://gtmfmdata.hashnode.dev/how-to-download-all-eu-legislation-as-json-regulations-directives-decisions)
- Medium: [How to get Norwegian restaurant inspection results as CSV or JSON](https://medium.com/@gddcy6fs/how-to-get-norwegian-restaurant-inspection-results-mattilsynet-smilefjes-as-csv-or-json-377cf20b6b97)

## Licence and credits

Code in this repository (the Python examples) is released under the [MIT licence](LICENSE). Data belongs to its publishers and keeps their licences: EUR-Lex / Publications Office of the EU (Decision 2011/833/EU), Mattilsynet (CC BY 4.0), Fiskeridirektoratet (NLOD 2.0), US state open-data portals, the Internet Archive and Mozilla AMO. Not affiliated with any of these organisations.

Questions or requests: open an issue in this repository or on the Actor's Issues tab on Apify.
