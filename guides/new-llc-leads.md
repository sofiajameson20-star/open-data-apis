---
title: "How to get a daily list of newly registered LLCs (free state data)"
description: "Get a daily list of newly registered LLCs and corporations from official Secretary of State open data (NY, CO, CT, OR)."
---

# How to get a daily list of newly registered LLCs

> Also published on dev.to: [How to get a daily list of newly registered LLCs (free state data)](https://dev.to/sofiajameson20star/how-to-get-a-daily-list-of-newly-registered-llcs-free-state-data-1co9)
>
> New businesses need bank accounts, insurance, bookkeeping, websites, payroll and software, usually in their first weeks. That is why **new LLC lists** are popular with agencies, accountants and SaaS sales teams. Many data vendors resell this as a subscription, but several states publish it for free.
>
> ## Where the data comes from
>
> Some Secretaries of State publish their full business-entity register on official open-data portals, updated daily:
>
> - **New York**: data.ny.gov (Active Corporations)
> - - **Colorado**: data.colorado.gov (Business Entities in Colorado)
>   - - **Connecticut**: data.ct.gov (Business Registry)
>     - - **Oregon**: data.oregon.gov (Active Businesses)
>      
>       - You can query each portal's Socrata API yourself, but every state uses different column names, entity-type codes and date fields.
>      
>       - ## A single daily feed for all four states
>      
>       - [New Business Filings Scraper](https://apify.com/andreaajohansen/us-new-business-filings) normalises the four registers into one format: company name, entity type (LLC, corporation, nonprofit...), filing date, status, business address and a link to the official record.
>
> Real rows from 30 November 2026:
>
> | entityName | entityType | state | filingDate | city |
> |---|---|---|---|---|
> | Kuhl Rides, LLC | LLC | CO | 2026-11-30 | Highlands Ranch |
>
> ### Steps
>
> 1. Open the Actor and press **Try for free**: 50 companies registered in the last 3 days.
> 2. 2. Choose states, "last N days" or a date range, entity types, city or ZIP prefix.
>    3. 3. Schedule it every morning and send the list to Google Sheets, HubSpot or Zapier.
>      
>       4. Cost: $0.01 per run plus $1 per 1,000 companies.
>      
>       5. ## Doing outreach responsibly
>      
>       6. The data is company-level public filing information. It does not include owner emails or phone numbers. If you contact new businesses, follow CAN-SPAM and state rules, and offer something useful rather than mass mail.
>
> ## Run it from Python
>
> A ready-to-run example is in [notebooks/us_new_business_filings.py](../notebooks/us_new_business_filings.py). It reads your token from the `APIFY_TOKEN` environment variable.
>
> ## More guides
>
> - [EUR-Lex Scraper – EU Legislation API](eu-legislation-json.md)
> - - [Norway Restaurant Inspection Scraper](norway-restaurant-inspections.md)
>   - - [Norway Fish Farm & Aquaculture License Scraper](norway-fish-farms.md)
>     - - [Wayback Machine Scraper – Snapshots & Archive.org Search](wayback-machine-snapshots.md)
>       - - [Firefox Extensions Scraper – AMO Users, Ratings & Reviews](firefox-extension-stats.md)
>        
>         - [All open data APIs](../)
>         - 
