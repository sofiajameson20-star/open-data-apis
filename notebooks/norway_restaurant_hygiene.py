"""Latest smilefjes result for 25 restaurants in Oslo.

Runs the Apify Actor https://apify.com/andreaajohansen/norway-restaurant-hygiene and prints the results.

Setup:
    pip install apify-client
    export APIFY_TOKEN=...   # your own token from https://console.apify.com/settings/integrations

Pay per result: you are charged by Apify for the rows you get (see the Actor's Pricing tab).
"""
import os
import sys

from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    sys.exit("Set the APIFY_TOKEN environment variable first.")

client = ApifyClient(token)
run_input = {
    "city": "Oslo",
    "maxItems": 25,
}

run = client.actor("andreaajohansen/norway-restaurant-hygiene").call(run_input=run_input)
items = client.dataset(run["defaultDatasetId"]).list_items().items
print(f"{len(items)} rows")
for item in items:
    print(item["inspectionDate"], item["grade"], item["smiley"], item["name"])
