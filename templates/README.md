# Workflow templates

Ready-to-import [n8n](https://n8n.io) workflows that run one of the Actors on a schedule and pass the results on. Each workflow calls the Actor through the Apify API endpoint `run-sync-get-dataset-items`, so it uses only n8n's built-in Schedule Trigger, HTTP Request, Code and Google Sheets nodes, with no community node needed.

| Template | Actor | Schedule |
|---|---|---|
| [n8n-daily-us-new-business-filings-to-google-sheets.json](n8n-daily-us-new-business-filings-to-google-sheets.json) | [New Business Filings Scraper](https://apify.com/andreaajohansen/us-new-business-filings) | Weekdays 07:00, appends new filings to a Google Sheet |
| [n8n-new-restaurant-hygiene-results-to-webhook.json](n8n-new-restaurant-hygiene-results-to-webhook.json) | [Norway Restaurant Inspection Scraper](https://apify.com/andreaajohansen/norway-restaurant-hygiene) | Daily 06:00, sends inspections from the last 3 days to a webhook |
| [n8n-daily-new-remote-jobs-to-webhook.json](n8n-daily-new-remote-jobs-to-webhook.json) | [Remote Jobs Scraper](https://apify.com/andreaajohansen/remote-jobs-aggregator) | Daily 07:00, sends only jobs not seen in earlier runs to a webhook |

## How to use

1. In n8n, create a workflow and import the JSON file (menu > Import from File, or paste the JSON onto the canvas).
2. In the HTTP Request node that calls Apify, replace `YOUR_TOKEN` with your own Apify API token (Apify Console > Settings > API & Integrations).
3. Set the destination: connect your Google account and replace `YOUR_SPREADSHEET_ID`, or replace `https://YOUR_WEBHOOK_URL` with your webhook. For email, replace the webhook node with n8n's Send Email or Gmail node.
4. Adjust the Actor input in the JSON body if you want other filters or limits, then activate the workflow.

Each run is billed at the Actor's pay-per-result price. The Actors' READMEs on Apify have a "Run it on a schedule" section with estimated monthly costs.
