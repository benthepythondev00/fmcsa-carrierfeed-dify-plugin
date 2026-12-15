# Privacy Policy for FMCSA CarrierFeed Dify Plugin

Last updated: 2026-12-15

This plugin is operated by Listingrail. It connects Dify to the FMCSA CarrierFeed API at `https://fmcsa.listingrail.com/mcp`.

## Data the plugin sends

When a tool runs, the plugin sends the tool parameters you provide (US state, fleet tier, cargo filter, authority class, recency days, keyword, USDOT number, or row limit) to `fmcsa.listingrail.com` over HTTPS. If you configure an optional API key, the plugin sends it in the `X-API-Key` header to authenticate your FMCSA CarrierFeed account.

The plugin does not send your prompts, conversation history, Dify project data, or any other workspace content.

## Data the plugin receives

The API returns public US DOT / FMCSA motor carrier registration records, including carrier name, USDOT number, address, fleet size, cargo flags, authority date, and, when published, business phone, business email, and officer name. Public preview responses mask phone, email, and officer fields.

## Storage and logging

The plugin does not collect, store, persist, or log tool inputs, API keys, or API responses on its runtime host. Requests are processed in memory and returned to Dify. Dify may retain tool inputs and outputs in your own workflow run logs according to your Dify configuration.

## Third parties

Requests go only to `fmcsa.listingrail.com`, operated by Listingrail. Source carrier records originate from the US Department of Transportation FMCSA Company Census dataset. The plugin does not share data with any other third party.

## Contact

Questions about this policy: support@listingrail.com
