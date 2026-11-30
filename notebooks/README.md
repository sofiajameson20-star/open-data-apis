---
title: Python examples for the open data Actors
description: Small Python scripts that run each GTMFM Data Actor with apify-client and print the results.
---

# Python examples

Each script runs one Actor with a small, cheap input and prints the rows. Install the client and set your own Apify token as an environment variable (tokens are never stored in these files):

```bash
pip install -r requirements.txt
export APIFY_TOKEN=your_token
python eur_lex_cellar.py
```

| Script | Actor |
|---|---|
| [eur_lex_cellar.py](eur_lex_cellar.py) | [andreaajohansen/eur-lex-cellar](https://apify.com/andreaajohansen/eur-lex-cellar) |
| [norway_restaurant_hygiene.py](norway_restaurant_hygiene.py) | [andreaajohansen/norway-restaurant-hygiene](https://apify.com/andreaajohansen/norway-restaurant-hygiene) |
| [norway_aquaculture_register.py](norway_aquaculture_register.py) | [andreaajohansen/norway-aquaculture-register](https://apify.com/andreaajohansen/norway-aquaculture-register) |
| [us_new_business_filings.py](us_new_business_filings.py) | [andreaajohansen/us-new-business-filings](https://apify.com/andreaajohansen/us-new-business-filings) |
| [internet_archive_wayback.py](internet_archive_wayback.py) | [andreaajohansen/internet-archive-wayback](https://apify.com/andreaajohansen/internet-archive-wayback) |
| [firefox_addons_amo.py](firefox_addons_amo.py) | [andreaajohansen/firefox-addons-amo](https://apify.com/andreaajohansen/firefox-addons-amo) |

[Back to the home page](../)
