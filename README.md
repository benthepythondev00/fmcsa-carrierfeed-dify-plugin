# FMCSA CarrierFeed for Dify

FMCSA CarrierFeed gives Dify agents, Chatflows, and Workflows live access to newly authorized US DOT / FMCSA motor carriers. The plugin calls the FMCSA CarrierFeed MCP endpoint at `https://fmcsa.listingrail.com/mcp` and exposes five read-only tools.

The data comes from the public US DOT FMCSA Company Census dataset (`az4n-8mr2`), with verified phone, email, officer name, power units, fleet tier, and cargo/Hazmat flags where published.

## Setup

1. Install **FMCSA CarrierFeed** from the Dify Marketplace.
2. Add any of the five tools to an Agent, Chatflow, or Workflow.
3. Leave the API key field blank to use the free public preview, or paste an optional Starter or Pro API key from `https://fmcsa.listingrail.com/portal` for unmasked contact fields and higher row limits.

## Credentials

- **API key:** optional. The public preview works with no key and returns masked phone, email, and officer fields with up to 15 rows per search.
- With a Starter or Pro API key, search and lookup return unmasked phone, email, officer name, and street address, and searches can return up to 100 rows.
- The key is sent only in the `X-API-Key` header to `fmcsa.listingrail.com`. The plugin does not log or store it.

## Connection requirements

Outbound HTTPS access to `fmcsa.listingrail.com` on port 443 is required. No other host is contacted by the plugin.

## Tools

| Tool | What it does |
| --- | --- |
| `search_new_authorities` | Search newly authorized carriers by state, fleet tier, cargo, authority class, recency in days, keyword, and row limit. |
| `lookup_usdot` | Look up one motor carrier by USDOT number. |
| `get_state_carrier_summary` | Get carrier counts, power units, drivers, phone and email fill rates, fleet breakdown, and latest authority date for a US state. |
| `list_states_coverage` | List carrier counts for all 50 US states plus DC. |
| `get_feed_stats` | Get overall feed totals, recent authority grants, latest add date, and contact fill rates. |

## Usage examples

- "Find Hazmat carriers authorized in Texas in the last 7 days."
- "Look up USDOT 4356789 and summarize its fleet size and authority date."
- "Which states added the most new motor carriers this week?"
- "Show phone and email coverage for California carriers."

## Limitations

- Public preview results are limited to 15 rows per search and mask contact fields.
- Vehicle count, driver count, and authority dates reflect the latest US DOT Company Census refresh published by FMCSA and may trail FMCSA systems by up to one business day.
- Results are public regulatory business records, not consumer data.

## Links

- Website: https://fmcsa.listingrail.com
- MCP documentation: https://fmcsa.listingrail.com/mcp/
- Source repository: https://github.com/benthepythondev00/fmcsa-carrierfeed-dify-plugin
- Contact: support@listingrail.com
